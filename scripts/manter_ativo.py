"""Rotina de manutenção da atividade: evita a pausa do Supabase e a hibernação do Streamlit Cloud.

É executada pelo GitHub Actions (.github/workflows/manter-ativo.yml), mas também
pode ser rodada localmente:

    python scripts/manter_ativo.py banco    # consultas simples no banco (DATABASE_URL)
    python scripts/manter_ativo.py app      # abre o aplicativo num navegador (APP_URL)

banco: o Supabase pausa projetos gratuitos com pouca atividade no banco por uma
       semana. A rotina executa algumas leituras a cada execução. Nada é gravado.
app:   o Streamlit Community Cloud hiberna apps sem visitas por 12 horas. A rotina
       abre o app num navegador de verdade (precisa de JavaScript para contar como
       visita) e, se ele estiver dormindo, clica em "Yes, get this app back up!".

O script retorna código diferente de zero em caso de falha, o que faz o GitHub
avisar por e-mail.

Requisitos: `pip install "psycopg[binary]"` (banco) e `pip install playwright`
seguido de `playwright install chromium` (app).
"""
import os
import sys
import time

TENTATIVAS = 3
ESPERA_ENTRE_TENTATIVAS = 20  # segundos
TEMPO_MAXIMO_APP = 240  # segundos para o app acordar e carregar
TEXTO_BOTAO_ACORDAR = "Yes, get this app back up!"

CONSULTAS = [
    ("usuários", "SELECT count(*) FROM usuarios"),
    ("produtos", "SELECT count(*) FROM produtos"),
    ("vendas", "SELECT count(*) FROM vendas"),
]


def _exigir_variavel(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        sys.exit(f"Variável de ambiente {nome} não configurada.")
    return valor


def manter_banco() -> None:
    import psycopg

    url = _exigir_variavel("DATABASE_URL")
    ultimo_erro: Exception | None = None
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            with psycopg.connect(url, connect_timeout=30, prepare_threshold=None) as conn:
                for rotulo, sql in CONSULTAS:
                    total = conn.execute(sql).fetchone()[0]
                    print(f"Banco ativo: {total} registro(s) em {rotulo}.")
            return
        except Exception as exc:  # noqa: BLE001 - qualquer falha de conexão conta
            ultimo_erro = exc
            print(f"Tentativa {tentativa}/{TENTATIVAS} falhou: {type(exc).__name__}")
            if tentativa < TENTATIVAS:
                time.sleep(ESPERA_ENTRE_TENTATIVAS)
    sys.exit(f"Não foi possível consultar o banco: {type(ultimo_erro).__name__}")


def _quadros_com(page, seletor: str) -> bool:
    """Procura o seletor na página e nos iframes (o app pode ser carregado dentro de um)."""
    for frame in page.frames:
        try:
            if frame.locator(seletor).count() > 0:
                return True
        except Exception:  # noqa: BLE001 - quadro em navegação
            continue
    return False


def manter_app() -> None:
    from playwright.sync_api import sync_playwright

    url = _exigir_variavel("APP_URL")
    with sync_playwright() as p:
        navegador = p.chromium.launch(
            executable_path=os.environ.get("CHROMIUM_PATH") or None,
            args=["--no-sandbox"],
        )
        try:
            page = navegador.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=60_000)

            limite = time.monotonic() + TEMPO_MAXIMO_APP
            acordou = False
            while time.monotonic() < limite:
                for frame in page.frames:
                    botao = frame.get_by_role("button", name=TEXTO_BOTAO_ACORDAR)
                    try:
                        if botao.count() > 0:
                            print("App hibernado: clicando em acordar.")
                            botao.first.click()
                            acordou = True
                            time.sleep(5)
                    except Exception:  # noqa: BLE001
                        continue
                dormindo = _quadros_com(page, f"text={TEXTO_BOTAO_ACORDAR}")
                if not dormindo and _quadros_com(page, '[data-testid="stApp"]'):
                    break
                time.sleep(3)
            else:
                sys.exit("O app não carregou dentro do tempo esperado.")

            # Mantém a sessão aberta por um instante para o Streamlit registrar a visita.
            time.sleep(10)
            print("App ativo" + (" (foi acordado agora)." if acordou else "."))
        finally:
            navegador.close()


def main() -> None:
    comandos = {"banco": manter_banco, "app": manter_app}
    if len(sys.argv) != 2 or sys.argv[1] not in comandos:
        sys.exit("Uso: python scripts/manter_ativo.py banco|app")
    comandos[sys.argv[1]]()


if __name__ == "__main__":
    main()
