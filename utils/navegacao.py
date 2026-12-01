"""Páginas do sistema: menu lateral e atalhos da página inicial, por perfil de acesso."""
from dataclasses import dataclass

from config import PERFIS, PERFIS_GESTAO

TODOS = PERFIS
GESTAO = PERFIS_GESTAO
SOMENTE_ADMIN = ("ADMIN",)


@dataclass(frozen=True)
class Pagina:
    secao: str
    arquivo: str
    titulo: str
    icone: str  # ícone Material do menu lateral
    perfis: tuple[str, ...]
    ilustracao: str | None = None  # arquivo em assets/icones (sem extensão)
    descricao: str = ""
    atalho: bool = False  # aparece como cartão na página inicial


PAGINAS = (
    Pagina("Geral", "views/inicio.py", "Início", ":material/home:", TODOS),
    Pagina(
        "Gestão", "views/bi.py", "Dashboard BI", ":material/monitoring:", GESTAO,
        "bi", "Indicadores e análises do negócio", True,
    ),
    Pagina(
        "Comercial", "views/vendas.py", "Vendas", ":material/point_of_sale:", TODOS,
        "vendas", "Registrar e consultar vendas", True,
    ),
    Pagina(
        "Comercial", "views/operacional.py", "Trocas e devoluções", ":material/swap_horiz:", TODOS,
        "trocas", "Atender pedidos pós-venda", True,
    ),
    Pagina(
        "Cadastros", "views/produtos.py", "Produtos", ":material/checkroom:", TODOS,
        "produtos", "Catálogo, tamanhos e cores", True,
    ),
    Pagina(
        "Cadastros", "views/clientes.py", "Clientes", ":material/person:", TODOS,
        "clientes", "Cadastro e consulta de clientes", True,
    ),
    Pagina(
        "Cadastros", "views/fornecedores.py", "Fornecedores", ":material/local_shipping:", GESTAO,
        "fornecedores", "Quem abastece a loja",
    ),
    Pagina(
        "Cadastros", "views/tabelas_auxiliares.py", "Tabelas auxiliares", ":material/tune:", GESTAO,
        "tabelas", "Categorias, tamanhos e cores",
    ),
    Pagina(
        "Suprimentos", "views/compras.py", "Compras", ":material/shopping_cart:", GESTAO,
        "compras", "Pedidos e recebimento de mercadoria", True,
    ),
    Pagina(
        "Suprimentos", "views/estoque.py", "Estoque", ":material/inventory_2:", TODOS,
        "estoque", "Saldos, movimentações e reposição", True,
    ),
    Pagina(
        "Financeiro", "views/financeiro.py", "Financeiro", ":material/account_balance:", GESTAO,
        "financeiro", "Contas, caixa e fluxo de caixa", True,
    ),
    Pagina(
        "Administração", "views/usuarios.py", "Usuários", ":material/group:", SOMENTE_ADMIN,
        "usuarios", "Acessos e perfis",
    ),
)

PAGINA_INICIAL = "views/inicio.py"


def paginas_do_perfil(perfil: str) -> list[Pagina]:
    return [p for p in PAGINAS if perfil in p.perfis]
