# GestWear ERP: Análise dos dados do dashboard de BI

Este documento complementa a Documentação 2 (BI). O item 1, **Descrição dos indicadores**, está na [documentação do sistema](DOCUMENTACAO.md#parte-2-1-descrição-dos-indicadores). Aqui estão os itens 2 (**Análise dos resultados**) e 3 (**Recomendações**), mantidos em arquivo separado porque dependem dos dados carregados no banco: quem reproduzir o sistema com outros dados terá outros resultados.

## Base da análise

| Item | Descrição |
|---|---|
| Dados | Base de demonstração carregada no sistema e exportada em 02/12/2026: 380 vendas entre 04/12/2025 e 01/12/2026, 90 compras, 33 trocas e devoluções, 13 produtos (60 SKUs), 40 clientes e 4 fornecedores |
| Período principal | Últimos 12 meses (03/12/2025 a 02/12/2026) |
| Período recente | Últimos 90 dias (04/09 a 02/12/2026), o padrão do painel, comparados aos 90 dias anteriores (06/06 a 03/09/2026) |
| Posição atual | Estoque, contas a pagar e a receber e saldos, que não dependem do período |

**Cuidados na leitura**

- Não há dados anteriores a dezembro de 2025, então o painel não tem comparação com o ano anterior.
- Dezembro de 2025 começa no dia 4 e dezembro de 2026 tem só 2 vendas: são meses incompletos.
- O giro e a cobertura de 12 meses não são confiáveis, porque o estoque no início do período é zero (o histórico começa em dezembro de 2025). Para estoque, a análise usa os 90 dias.
- As causas apontadas para tendências (como sazonalidade) são hipóteses: os dados mostram o que aconteceu, não o motivo.

---

## 2. Análise dos resultados

### 2.1 Desempenho geral (12 meses)

| Indicador | Valor | Leitura |
|---|---|---|
| Faturamento | R$ 103.145,07 | 380 vendas, ticket médio de R$ 271,43 e 2,71 itens por venda |
| Devoluções e trocas | R$ 4.978,00 devolvidos, R$ 2.528,30 em itens novos | Receita líquida de R$ 100.695,37 |
| CMV | R$ 42.948,42 | Custo das mercadorias que saíram da loja |
| Margem bruta | R$ 57.746,95 (57,35%) | Margem elevada e estável entre produtos (53,7% a 64,3%) |
| Despesas operacionais | R$ 40.378,81 | 40,1% da receita líquida |
| Resultado | R$ 17.368,14 | 17,2% da receita líquida |

**Interpretação**

- A operação é lucrativa: todos os meses completos fecharam com resultado positivo.
- As despesas são majoritariamente fixas: salários (47,5%) e aluguel (29,7%) somam 77,3% do total. Com despesas médias de cerca de R$ 3.365 por mês e margem de 57,35%, o **ponto de equilíbrio é de aproximadamente R$ 5,9 mil de receita líquida por mês**. A receita média foi de R$ 8,4 mil, cerca de 30% acima desse ponto.
- Março de 2026 mostra a fragilidade desse modelo: com receita líquida de R$ 5.849,25 (quase exatamente o ponto de equilíbrio), o resultado foi de R$ 48,79.

### 2.2 Tendências no tempo

| Mês | Faturamento | Vendas | Ticket médio | Margem bruta | Resultado |
|---|---|---|---|---|---|
| Dez/2025 (parcial) | R$ 8.333,65 | 30 | R$ 277,79 | 58,5% | R$ 1.369,76 |
| Jan/2026 | R$ 8.295,75 | 32 | R$ 259,24 | 58,4% | R$ 1.505,30 |
| Fev | R$ 8.284,25 | 30 | R$ 276,14 | 58,0% | R$ 1.363,75 |
| Mar | R$ 6.189,05 | 24 | R$ 257,88 | 57,8% | R$ 48,79 |
| Abr | R$ 6.317,97 | 27 | R$ 234,00 | 57,6% | R$ 339,90 |
| Mai | R$ 8.110,34 | 30 | R$ 270,34 | 57,1% | R$ 964,31 |
| Jun | R$ 8.350,99 | 31 | R$ 269,39 | 57,5% | R$ 1.431,68 |
| Jul | R$ 7.962,24 | 28 | R$ 284,37 | 56,8% | R$ 1.128,99 |
| Ago | R$ 8.880,31 | 35 | R$ 253,72 | 58,0% | R$ 1.422,11 |
| Set | R$ 8.924,49 | 30 | R$ 297,48 | 55,9% | R$ 1.480,58 |
| Out | R$ 11.721,32 | 37 | R$ 316,79 | 56,4% | R$ 3.207,32 |
| Nov | R$ 11.065,31 | 44 | R$ 251,48 | 56,9% | R$ 2.699,58 |

**Padrões identificados**

- **Queda em março e abril:** o faturamento caiu 25,3% de fevereiro para março e só voltou ao patamar anterior em maio. Os dados não explicam a causa, mas o período concentra o pior resultado do ano.
- **Salto em outubro e novembro:** a média dos dois meses (R$ 11,4 mil) é 43,8% maior que a média de janeiro a setembro (R$ 7,9 mil). Em novembro, o crescimento veio do volume (44 vendas, o maior do ano), com ticket médio 20,6% menor que em outubro. Pode indicar sazonalidade de fim de ano, o que só dezembro e os anos seguintes confirmariam.
- **Erosão gradual da margem:** a margem bruta caiu de 58,5% (dez/2025) para 55,9% (set/2026), recuperando-se pouco em outubro e novembro. No comparativo trimestral, são 56,47% contra 57,35%.
- **Resultado semanal engana:** nas semanas de 31/08, 07/09, 05/10 e 09/11 o resultado foi negativo, porque aluguel e salários vencem em semanas específicas. A leitura correta é mensal.

**Últimos 90 dias contra os 90 anteriores**

| Indicador | Últimos 90 dias | 90 dias anteriores | Variação |
|---|---|---|---|
| Faturamento | R$ 31.778,51 | R$ 23.937,61 | +32,8% |
| Vendas | 109 | 90 | +21,1% |
| Ticket médio | R$ 291,55 | R$ 265,97 | +9,6% |
| Margem bruta | 56,47% | 57,35% | -0,9 ponto percentual |
| Despesas | R$ 10.175,95 | R$ 9.004,08 | +13,0% |
| Resultado | R$ 7.432,17 | R$ 4.244,80 | +75,1% |
| Desconto médio | 1,76% | 2,56% | -31,2% |
| Taxa de devolução (valor) | 4,46% | 5,12% | -12,9% |

O trimestre recente é claramente melhor: cresceu mais do que as despesas, e o resultado quase dobrou.

### 2.3 Vendas

**Formas de pagamento (12 meses)**

| Forma | Vendas | % das vendas | Faturamento | % do faturamento | Ticket médio |
|---|---|---|---|---|---|
| Pix | 129 | 33,9% | R$ 37.129,40 | 36,0% | R$ 287,82 |
| Crédito | 104 | 27,4% | R$ 25.765,66 | 25,0% | R$ 247,75 |
| Débito | 89 | 23,4% | R$ 25.311,07 | 24,5% | R$ 284,39 |
| Dinheiro | 58 | 15,3% | R$ 14.938,94 | 14,5% | R$ 257,57 |

- O Pix lidera em vendas e em ticket. O crédito tem o menor ticket médio.
- Das 104 vendas no crédito, 56 foram em 1x e 48 parceladas (46,2%). As parceladas somam R$ 12.787,81, ou 12,4% do faturamento, e é nelas que nascem as contas a receber em aberto.

**Dia da semana:** o sábado concentra 22,6% das vendas e 27,2% do faturamento, com média de R$ 539,06 por sábado, 4,6 vezes a média do domingo (R$ 117,45, o pior dia). Nos últimos 90 dias a concentração é ainda maior: o sábado responde por 33,2% do faturamento, com R$ 812,37 por dia. Quinta e sexta são os dias fortes depois do sábado (R$ 299,31 e R$ 287,42).

**Vendedores (12 meses)**

| Vendedor | Vendas | Faturamento | % do total | Ticket médio | Desconto sobre o bruto |
|---|---|---|---|---|---|
| Ana Souza | 153 | R$ 42.334,92 | 41,0% | R$ 276,70 | 0,50% |
| Carla Mendes | 94 | R$ 28.103,15 | 27,2% | R$ 298,97 | 0,88% |
| Bruno Lima | 111 | R$ 28.009,46 | 27,2% | R$ 252,34 | 2,22% |
| Diego Martins (Gerente) | 22 | R$ 4.697,54 | 4,6% | R$ 213,52 | 17,92% |

- Ana vende mais em volume; Carla tem o maior ticket com pouco desconto.
- **Descontos concentrados:** 304 das 380 vendas (80%) não tiveram desconto, e o total concedido foi de R$ 2.126,93 (2,0% do valor bruto). Porém todas as 22 vendas com desconto acima de 10% são de Diego Martins, que sozinho concede 48,2% de todo o desconto dado (R$ 1.025,86) vendendo 5,8% do total. Bruno responde por mais 29,9%. O ticket de Diego é o menor da equipe.
- Os descontos acima de 10% só podem ser dados por gestão (regra do sistema), o que explica a concentração, mas não justifica o volume: o valor equivale a 1,8% da margem bruta do ano.

**Clientes:** 53,7% das vendas têm cliente identificado (204 de 380), e 34 dos 40 clientes cadastrados compraram no ano. A receita é concentrada: os 3 maiores clientes representam 19,0% do faturamento e os 10 maiores, 37,0%.

### 2.4 Produtos e estoque

**Concentração e margem**

| Produto ou categoria | Faturamento | % do total | Margem |
|---|---|---|---|
| Calça Jeans Slim | R$ 24.484,37 | 23,7% | 55,1% |
| Vestido Floral Midi | R$ 16.480,29 | 16,0% | 56,9% |
| Moletom Canguru | R$ 13.111,79 | 12,7% | 57,2% |
| Camiseta Básica Algodão | R$ 13.003,92 | 12,6% | 60,4% |
| Categoria Calças | R$ 32.317,34 | 31,3% | 55,6% |
| Categoria Camisetas | R$ 17.726,00 | 17,2% | 60,0% |

- **Curva ABC:** 6 produtos (classe A) geram 81,0% do faturamento, 4 (classe B) 15,6% e 3 (classe C: Cinto de Couro, Kit de Meias e Boné) apenas 3,5%. Os 3 primeiros produtos somam 52,4%.
- A Camiseta Básica é o item de maior volume (268 unidades, 26% das peças) mas só 12,6% do faturamento, com a maior margem entre os produtos de volume. A Calça Jeans Slim, que mais fatura, tem uma das menores margens (55,1%), assim como a Camisa Linho (53,7%). As maiores margens estão em itens de baixo valor: Cueca (64,3%) e Kit de Meias (63,6%).

**Tamanhos e cores:** o tamanho M responde por 38,4% das unidades e o G por 28,2%, enquanto o GG representa 4,4%. As cores neutras (Preto, Azul Marinho, Cinza e Branco) somam 69,3% das unidades, e o Preto sozinho, 33,1%. Marrom (7 unidades), Azul (9) e Vermelho (15) quase não saem.

**Estoque atual:** 274 unidades, R$ 12.827,36 ao custo e R$ 30.312,60 ao preço de venda (margem potencial de 57,7%). Não há SKU zerado. A cobertura média é de cerca de 85 dias (estoque a custo dividido pelo CMV dos últimos 90 dias).

**Giro e cobertura por categoria (90 dias)**

| Categoria | Giro | Cobertura | Leitura |
|---|---|---|---|
| Bermudas e Shorts | 2,06 | 34 dias | Gira rápido e já está com 13 unidades |
| Íntimas e Meias | 1,50 | 58 dias | Saudável |
| Calças | 1,37 | 61 dias | Saudável, mas é a categoria mais importante |
| Camisetas | 1,17 | 75 dias | Adequado |
| Vestidos e Saias | 0,96 | 87 dias | Adequado |
| Agasalhos | 0,59 | 159 dias | Estoque alto para a saída |
| Acessórios | 0,51 | 153 dias | Estoque alto para a saída |
| Camisas | 0,42 | 214 dias | Pior giro, com a menor margem entre os produtos |

**SKUs em estoque crítico (5)**

| SKU | Estoque (mín. 2) | Cobertura | Observação |
|---|---|---|---|
| Bermuda Tactel M Azul Marinho | 1 | 5,6 dias | Risco imediato de ruptura (vendeu 16 unidades em 90 dias) |
| Calça Jeans Slim 42 Jeans Claro | 1 | 18 dias | Cobertura de 1,5 vez o prazo do fornecedor de jeans (12 dias) |
| Cinto Couro UN Preto | 1 | 18 dias | |
| Camiseta Básica G Azul Marinho | 2 | 45 dias | |
| Vestido Floral Midi G Verde | 2 | 45 dias | |

**Estoque parado:** nos 90 dias há 5 SKUs sem venda (R$ 1.591,85 ao custo). Em 12 meses, 3 deles nunca venderam nenhuma unidade: Casaco Tricot M Vermelho, Camisa Linho G Azul e Calça Jogger G Cinza, com 5 unidades cada. Imobilizam R$ 999,15 ao custo, o equivalente a R$ 2.348,50 ao preço de venda.

### 2.5 Financeiro

**Despesas (12 meses):** Salários e Encargos R$ 19.200,00 (47,5%), Aluguel R$ 12.000,00 (29,7%), Impostos e Taxas R$ 3.429,07 (8,5%), Marketing R$ 2.787,30 (6,9%), Energia e Água R$ 2.435,15 (6,0%) e Outras R$ 527,29 (1,3%). Todas estão pagas, sem pendência.

**Fluxo de caixa**

- O saldo foi de R$ 43.000,00 para R$ 45.635,20 (+R$ 2.635,20, ou 6,1%), com entradas de R$ 95.352,91 e saídas de R$ 92.717,71.
- Dezembro de 2025 teve saída líquida de R$ 10.693,99 (saídas de R$ 16.315,69, contra apenas R$ 1.844,85 de compras do mês), possivelmente por pagamentos de obrigações anteriores ao período. Desde então, o saldo subiu R$ 13.329,19 (+41,3%) e os últimos quatro meses fecharam positivos.
- O resultado contábil (R$ 17.368,14) é bem maior que a variação do caixa (R$ 2.635,20). Parte da diferença está nos R$ 7.809,16 ainda a receber, e o restante nas saídas de dezembro de 2025.

**Caixa e bancos**

| Conta | Saldo atual | Saldo conciliado | Movimentos pendentes de conciliação |
|---|---|---|---|
| Caixa da Loja | R$ 15.489,24 (33,9%) | R$ 14.396,82 | 5 |
| Conta Bancária | R$ 30.145,96 | R$ 28.972,01 | 53 |
| Total | R$ 45.635,20 | R$ 43.368,83 | 58 |

Há R$ 2.266,37 (5,0% da liquidez) ainda não conciliados, e um terço do dinheiro está no caixa físico da loja.

**Contas a receber:** R$ 7.809,16 em aberto, dos quais R$ 3.362,80 (43,1%) já vencidos, em 14 parcelas. O envelhecimento mostra o risco: R$ 1.341,35 de 1 a 30 dias, R$ 580,21 de 31 a 60 dias e R$ 1.441,24 acima de 90 dias (42,9% do vencido).

| Cliente em atraso | Parcelas | Valor | Maior atraso |
|---|---|---|---|
| Maria Gomes Nunes | 3 | R$ 1.025,72 | 166 dias |
| Patrícia Lima Nunes | 4 | R$ 899,15 | 178 dias |
| João Souza Ribeiro | 3 | R$ 694,40 | 244 dias |
| Beatriz Rocha Ferreira | 1 | R$ 389,60 | 91 dias |
| Beatriz Barbosa Lima | 1 | R$ 159,90 | 151 dias |
| Beatriz Rocha Santos | 1 | R$ 159,90 | 123 dias |
| Thiago Ribeiro Costa | 1 | R$ 34,13 | 3 dias |

**Achado importante:** os 7 clientes em atraso estão todos entre os 10 maiores clientes por faturamento (João Souza Ribeiro é o primeiro), e vários compraram de novo em novembro, já com parcelas vencidas há meses.

**Contas a pagar:** R$ 6.204,28 em aberto, nenhuma vencida (R$ 2.575,14 vencem em 7 dias e R$ 5.088,96 em 30). A loja paga em dia.

**Projeção de 30 dias:** o saldo iria de R$ 45.635,20 para R$ 46.493,95 (+R$ 858,75), com R$ 5.947,71 a receber e R$ 5.088,96 a pagar. Isso depende de receber os R$ 3.362,80 em atraso: sem eles, o saldo cairia R$ 2.504,05. A projeção considera só títulos já lançados, não vendas futuras.

### 2.6 Operações: devoluções, trocas e compras

**Pós-venda:** foram 33 operações (17 devoluções e 16 trocas), ou 8,7% das vendas. O valor devolvido equivale a 4,83% do faturamento e 3,4% das unidades. Em metade do valor devolvido (50,8%) o cliente levou outros produtos na troca (R$ 2.528,30 em itens novos), o que preserva parte da receita.

| Motivo | Operações | % | Valor devolvido |
|---|---|---|---|
| Tamanho inadequado | 16 | 48,5% | R$ 2.406,80 |
| Arrependimento | 9 | 27,3% | R$ 1.412,00 |
| Defeito | 4 | 12,1% | R$ 549,60 |
| Outro | 4 | 12,1% | R$ 609,60 |

- O tamanho é a principal causa de retorno, quase metade dos casos e do valor.
- **Defeitos:** são só 4 operações (perda de R$ 240,86 ao custo), mas 3 delas ocorreram nos últimos 90 dias (perda de R$ 171,60, contra zero nos 90 dias anteriores). Atingiram Calça Jeans Slim, Camiseta Básica e Vestido Floral, produtos diferentes.
- **Produtos mais devolvidos:** Calça Jeans Slim (10 unidades, 7,2% das vendidas), Moletom Canguru (7 unidades, 8,3%, o maior índice) e Vestido Floral Midi (7 unidades, 7,1%). Os três concentram 24 das 35 unidades devolvidas (68,6%) e são justamente os de maior faturamento. A Camiseta Básica, mesmo com 268 vendas, tem índice de 1,5%.

**Compras e fornecedores (12 meses)**

| Fornecedor | Valor | % | Unidades | Prazo médio | Pedidos pendentes |
|---|---|---|---|---|---|
| Jeans Nordeste Indústria | R$ 13.604,04 | 33,4% | 188 | 12 dias | 2 |
| Confecções Boa Vista | R$ 10.623,43 | 26,1% | 191 | 5 dias | 0 |
| Malharia Recife | R$ 8.365,63 | 20,6% | 440 | 3 dias | 0 |
| Tecelagem Agreste | R$ 8.084,21 | 19,9% | 131 | 7 dias | 0 |

- O fornecedor com maior volume (R$ 72,36 por unidade, perfil compatível com calças) também é o de maior prazo e é o único com pedidos pendentes. Isso se conecta ao risco de ruptura da Calça Jeans Slim.
- As compras do ano (R$ 40.677,31) ficaram 5,3% abaixo do CMV, o que indica leve redução de estoque. Novembro teve a maior compra do ano (R$ 6.121,17), acompanhando o pico de vendas.

### 2.7 Relação entre os indicadores e o desempenho do sistema

Os números do painel foram conferidos entre si, e as visões independentes fecham:

| Conferência | Resultado |
|---|---|
| Faturamento por forma de pagamento, por vendedor e por dia da semana | Cada uma soma R$ 103.145,07, igual ao faturamento total |
| Receita líquida | R$ 103.145,07 - R$ 4.978,00 + R$ 2.528,30 = R$ 100.695,37 |
| Margem bruta e resultado | R$ 100.695,37 - R$ 42.948,42 = R$ 57.746,95; menos R$ 40.378,81 = R$ 17.368,14 |
| Compras por mês e por fornecedor | Ambas somam R$ 40.677,31 |
| Saldo final do fluxo de caixa e saldos das contas | R$ 45.635,20 nos dois casos (R$ 15.489,24 + R$ 30.145,96) |
| SKUs com estoque zerado | 0, em linha com a regra de estoque não negativo |

**O que isso significa**

- **A integração entre módulos é consistente:** vendas, estoque, compras, devoluções e financeiro alimentam o BI sem divergência de valores, o que valida a regra de que cada operação grava seus efeitos na mesma transação.
- **Os pontos fracos são de gestão, não de dados:** inadimplência (43,1% do a receber vencido), descontos concentrados, devoluções por tamanho, estoque parado e caixa físico elevado. O sistema os evidencia, mas ainda não impede nem sinaliza todos eles (ver 3.2).
- **O financeiro mostra disciplina de pagamento:** nenhuma conta a pagar vencida, contra um terço dos recebíveis em atraso. A loja honra seus compromissos, mas não cobra com a mesma regularidade.
- **Limitação do indicador de giro:** quando o período começa antes do primeiro registro de estoque, o giro anual fica superestimado. Por isso a análise usa os 90 dias.

---

## 3. Recomendações

### 3.1 Ações para a loja

| Prioridade | Ação | Evidência | Resultado esperado |
|---|---|---|---|
| Alta | Repor com urgência a Bermuda Tactel M Azul Marinho e a Calça Jeans Slim 42 Jeans Claro, e cobrar a entrega dos 2 pedidos pendentes da Jeans Nordeste | Cobertura de 5,6 e 18 dias; prazo do fornecedor de 12 dias | Evitar a perda de vendas nos itens de maior giro e de maior faturamento |
| Alta | Cobrar os R$ 3.362,80 vencidos, começando pelos R$ 1.441,24 com mais de 90 dias e pelos três maiores devedores (Maria Gomes Nunes, Patrícia Lima Nunes e João Souza Ribeiro, R$ 2.619,27 no total). Negociar o pagamento e não liberar novas vendas parceladas a quem está em atraso | 43,1% do a receber vencido; os 7 devedores são grandes clientes que seguem comprando | Recuperar caixa e reduzir o risco de perda definitiva, preservando a relação com bons clientes |
| Alta | Revisar os descontos acima de 10%: definir um teto, exigir justificativa e acompanhar por vendedor | 22 vendas, todas de um único gerente, R$ 1.025,86 (48,2% de todo desconto) | Proteger a margem, que já caiu mais de 2 pontos percentuais no ano |
| Alta | Reduzir devoluções por tamanho: criar tabela de medidas, confirmar o tamanho com o cliente na venda e treinar a equipe, começando por Moletom, Calça Jeans Slim e Vestido Floral | 48,5% das operações são por tamanho; 3 produtos geram 68,6% das unidades devolvidas | Menos trocas e estornos, e menos horas de atendimento pós-venda |
| Média | Liquidar o estoque parado (Casaco Tricot M Vermelho, Camisa Linho G Azul e Calça Jogger G Cinza) com promoção dentro da faixa de 10% e suspender a recompra desses SKUs | R$ 999,15 ao custo parados por 12 meses | Transformar até R$ 2.348,50 em caixa e liberar espaço |
| Média | Reduzir as compras de Camisa Linho, Agasalhos e Acessórios e priorizar Bermudas, Íntimas e Calças | Cobertura de 214, 159 e 153 dias contra 34 a 61 dias nas categorias de maior giro | Melhorar o giro e diminuir capital parado (hoje R$ 12.827,36 em estoque) |
| Média | Investigar com os fornecedores os 3 defeitos recentes e acompanhar a taxa de defeito por produto | 3 de 4 defeitos do ano ocorreram nos últimos 90 dias | Identificar um problema de qualidade antes que se repita |
| Média | Depositar periodicamente o excesso do Caixa da Loja e conciliar caixa e banco toda semana | R$ 15.489,24 em dinheiro físico; 58 movimentos pendentes (R$ 2.266,37) | Reduzir o risco de perda ou furto e manter o saldo confiável |
| Média | Planejar o calendário: campanhas em março e abril (queda de 25%), estoque de segurança para o pico de fim de ano e reforço de equipe aos sábados, com ações para quarta e domingo | Sábado = 27,2% do faturamento; domingo é 4,6 vezes menor; março rente ao ponto de equilíbrio | Suavizar a receita e proteger o resultado nos meses fracos |
| Baixa | Cadastrar mais clientes na venda e criar um programa de fidelidade para os maiores (depois de regularizar os atrasos) | 46,3% das vendas sem cliente identificado; 10 clientes geram 37,0% da receita | Base para relacionamento, cobrança e vendas recorrentes |
| Baixa | Acompanhar a margem mensalmente e revisar preços dos itens de menor margem (Calça Jeans Slim, Camisa Linho) | Margem de 58,5% para 55,9% entre dez/2025 e set/2026 | Conter a erosão da margem |

### 3.2 Melhorias sugeridas para o sistema

| Melhoria | Justificativa |
|---|---|
| Alertar (ou bloquear) venda parcelada para cliente com parcelas vencidas | Hoje a venda não consulta a inadimplência, e os 7 clientes em atraso continuaram comprando |
| Transferência entre contas financeiras (sangria e depósito) | O sistema não permite mover dinheiro do Caixa para o banco, e o caixa físico guarda 33,9% da liquidez |
| Ponto de reposição calculado pela venda média diária e pelo prazo do fornecedor, em vez de estoque mínimo fixo, e vínculo do produto com seu fornecedor principal | O mínimo de 2 unidades não considera o giro nem o prazo: a Bermuda vende 16 por trimestre e a Calça Jeans leva 12 dias para chegar |
| Motivo obrigatório para desconto acima de 10% e relatório de descontos por vendedor | Os descontos altos estão concentrados em uma pessoa, sem registro do porquê |
| Registro do fornecedor ou lote nas devoluções por defeito | Permite relacionar defeitos a fornecedores e agir sobre a origem do problema |
| No BI: ponto de equilíbrio mensal, metas por mês e aviso quando o giro é calculado com estoque inicial zero | O ponto de equilíbrio (cerca de R$ 5,9 mil) explica o risco de março, e o giro de 12 meses induz a erro na leitura |

### 3.3 Justificativa geral

As recomendações seguem a ordem do impacto financeiro e do risco: primeiro o que **evita perda imediata** (ruptura nos itens campeões, inadimplência e descontos), depois o que **libera capital** (estoque parado e compras mal dimensionadas) e, por fim, o que **melhora a gestão** (calendário, relacionamento com clientes e indicadores). As melhorias de sistema priorizam fechar as lacunas que permitem os problemas identificados: o sistema já registra tudo de forma consistente, e o próximo passo é usar os dados para alertar e orientar a decisão no momento da venda e da compra.

### 3.4 Limitações

- A análise cobre uma única loja e 12 meses de histórico, sem comparação com o ano anterior.
- Tendências sazonais e causas de variação são hipóteses e precisam de mais meses de dados para confirmação.
- A projeção de caixa considera apenas títulos já lançados.
