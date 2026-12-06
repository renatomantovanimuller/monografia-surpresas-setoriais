# Surpresas de política monetária e sensibilidade setorial do mercado acionário brasileiro

[![Verificação](https://github.com/renatomantovanimuller/monografia-surpresas-setoriais/actions/workflows/verificacao.yml/badge.svg)](https://github.com/renatomantovanimuller/monografia-surpresas-setoriais/actions/workflows/verificacao.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-3776AB)
![Reprodutível](https://img.shields.io/badge/resultados-100%25%20reprodut%C3%ADveis-2ea44f)

Repositório de código, dados e resultados da monografia de graduação em Ciências Econômicas apresentada ao
Departamento de Economia da Faculdade de Economia, Administração e Contabilidade de Ribeirão Preto da
Universidade de São Paulo (FEA-RP/USP).

**Autor:** Renato Mantovani Muller  ·  **Orientador:** Prof. Dr. Gian Paulo Soave

---

## Resumo

O trabalho avalia como os setores do mercado acionário brasileiro reagem às surpresas de política monetária do
Copom e se a heterogeneidade dessas reações é explicada pelas diferenças de exposição ao risco de mercado. O
exercício adapta ao Brasil a análise setorial de Bernanke e Kuttner (2005), combinando a série mensal de
surpresas monetárias de Gomes, Iachan, Ruhe e Santos (2025), medida nos contratos futuros de DI em torno de cada
reunião do Copom, com os retornos de sete carteiras setoriais do NEFIN entre 2003 e 2023. A resposta de cada
setor é comparada com a resposta implícita pelo seu beta de mercado; se as duas coincidem, a heterogeneidade
setorial reflete apenas exposições distintas ao mercado.

## Estratégia empírica

Com retornos mensais em pontos percentuais e a surpresa $S_t$ em pontos percentuais ($S_t > 0$ indica aperto não
antecipado), a análise segue quatro passos:

| Passo | Equação | Objeto |
|---|---|---|
| 1 | $R_{m,t} = a_m + \gamma_m S_t + u_{m,t}$ | resposta do mercado agregado |
| 2 | $R_{i,t} = a_i + \gamma_i S_t + u_{i,t}$ | resposta de cada setor e teste de igualdade |
| 3 | $R_{i,t} - R_{f,t} = \alpha_i + \beta_i (R_{m,t} - R_{f,t}) + \varepsilon_{i,t}$ | beta de mercado de cada setor |
| 4 | $d_i = \gamma_i - \beta_i \gamma_m$ | desvio entre a resposta observada e a implícita pelo beta |

A inferência usa erros-padrão de Newey-West, teste de Wald com setores empilhados, *bootstrap* em blocos móveis
para os desvios $d_i$, correção de Holm para comparações múltiplas e teste conjunto $H_0: d_1 = \dots = d_7 = 0$.
A robustez cobre duas amostras, a exclusão das maiores surpresas, os meses com reunião e a substituição da
surpresa pelo choque monetário estrutural (proxy-SVAR) dos mesmos autores. A fundamentação completa está em
[`METODOLOGIA.md`](METODOLOGIA.md).

## Resultados preliminares

- O retorno mensal do mercado não responde de forma estatisticamente significativa à surpresa
  ($\hat\gamma_m = -2{,}64$, p = 0,45, em 2003–2023), e o sinal se inverte na amostra 2007–2023.
- As respostas setoriais diferem entre si (Wald, p < 0,001) e não são proporcionais aos betas: a hipótese de
  desvios nulos é rejeitada nas duas amostras.
- Os desvios mais nítidos são do setor financeiro (positivo) e da indústria (negativo), mas perdem significância
  na amostra 2007–2023 e desaparecem com o choque estrutural, o que os associa à informação revelada no anúncio
  do Copom.

<p align="center">
  <img src="resultados/figuras/f06_45graus.png" width="860"
       alt="Resposta observada versus resposta implícita pelo beta, por setor, nas duas amostras">
</p>

Todas as tabelas e figuras estão reunidas em [`resultados/RELATORIO.md`](resultados/RELATORIO.md).

## Reprodução

Requer Python 3.11 ou superior. Funciona em Windows, macOS e Linux.

```bash
git clone https://github.com/renatomantovanimuller/monografia-surpresas-setoriais.git
cd monografia-surpresas-setoriais
pip install -r requirements.txt

python main.py --verificar  # confere os hashes dos dados brutos e roda os testes de integridade
python main.py --tudo       # reproduz todas as etapas, dos dados brutos ao relatório
```

Cada etapa também pode ser executada isoladamente:

```bash
python main.py              # menu interativo
python main.py --listar     # estado de cada etapa (última execução, entradas disponíveis)
python main.py 1-3          # etapas 1 a 3
python main.py 6            # só a etapa 6
```

Todas as escolhas de especificação (amostras, variantes de robustez, nível de confiança, parâmetros do
*bootstrap*) estão em [`config.yaml`](config.yaml).

## Etapas do pipeline

| # | Etapa | Saídas |
|---|---|---|
| 1 | Retornos mensais do NEFIN (diário → mensal) e validação contra o arquivo mensal publicado | `data/processed/retornos_mensais.csv`, `n_acoes_mensal.csv` |
| 2 | Séries mensais de surpresa e de choque estrutural; conferência de eventos, sinal e agregação | `data/processed/surpresa_mensal.csv`, `surpresa_eventos.csv` |
| 3 | Base mensal e estatísticas descritivas | Tabelas 1–3, Figuras 1–3 |
| 4 | Passo 3: betas de mercado | Tabela 4, Figura 4 |
| 5 | Passos 1 e 2: resposta do mercado e dos setores; teste de igualdade | Tabelas 5–6, Figura 5 |
| 6 | Passo 4: resposta observada × implícita pelo beta | Tabelas 7–9, Figura 6 |
| 7 | Robustez amostral: sem as 5 maiores surpresas; só meses com reunião | Tabelas 10–11, Figura 7 |
| 8 | Robustez: choque monetário estrutural no lugar da surpresa | Tabelas 12–16, Figuras 8–9 |
| 9 | Relatório consolidado | `resultados/RELATORIO.md` |

Cada etapa confere se suas entradas existem e indica qual etapa executar antes, se faltar algo. As etapas de
estimação rodam as duas especificações: **principal** (jan./2003–dez./2023, 252 meses) e **amostra comum**
(fev./2007–dez./2023, 203 meses, período em que as sete carteiras coexistem).

## Estrutura do repositório

```
├── main.py                      ponto de entrada (menu e linha de comando)
├── config.yaml                  escolhas de especificação: amostras, robustez, bootstrap, IC
├── METODOLOGIA.md               estratégia empírica, dados, inferência e robustez
├── CITATION.cff                 metadados de citação
├── data/
│   ├── raw/                     dados originais, nunca editados (+ SHA256SUMS.txt e FONTES.md)
│   └── processed/               séries geradas pelas etapas 1 e 2
├── src/monografia/
│   ├── config.py                caminhos e leitura do config.yaml
│   ├── dados.py                 base mensal analítica
│   ├── estatistica.py           MQO com Newey-West, bootstrap em blocos, Holm
│   ├── comparacao.py            Passo 4 (γᵢ × βᵢγₘ) com inferência por bootstrap
│   ├── saidas.py                tabelas (CSV + Markdown) e padrão visual das figuras
│   ├── registro.py              trilha de auditoria
│   └── etapas/e01 … e09         uma etapa por arquivo
├── tests/test_integridade.py    testes das transformações de dados
└── resultados/
    ├── tabelas/                 cada tabela em .csv (valores completos) e .md (formatada)
    ├── figuras/                 PNG em 300 dpi; figuras/documento/ traz as versões sem título
    ├── logs/                    um registro JSON por execução de etapa
    └── RELATORIO.md             todas as tabelas e figuras em um só documento
```

## Auditoria

- **Dados brutos imutáveis.** `data/raw/SHA256SUMS.txt` registra o hash de cada arquivo, e
  [`data/raw/FONTES.md`](data/raw/FONTES.md) registra a origem e a data de download.
- **Validações automáticas.** A agregação mensal reproduz o arquivo mensal do NEFIN; a série de surpresas
  reconstruída é idêntica à publicada pelos autores; o número de reuniões (179) e a convenção de sinal são
  conferidos. As etapas são interrompidas se alguma validação falhar.
- **Integração contínua.** A cada atualização do repositório, o GitHub Actions confere os hashes dos dados e
  executa os testes de integridade.
- **Registro por execução.** `resultados/logs/` guarda, para cada etapa executada, o commit, o hash do
  `config.yaml`, o hash de cada entrada e saída, um resumo numérico e as versões dos pacotes.
- **Nenhum resultado editado manualmente.** Tabelas, figuras e relatório são gerados pelo código; qualquer
  alteração de resultado passa pelo `config.yaml` ou pelo código e fica registrada no histórico do Git.

## Dados

| Fonte | Conteúdo |
|---|---|
| [NEFIN/FEA-USP](https://nefin.com.br) | carteiras setoriais ponderadas por valor, fator de mercado e taxa livre de risco, em frequência diária |
| [Gomes, Iachan, Ruhe e Santos (2025)](https://sites.google.com/view/anapaularuhe/research) | surpresas monetárias por reunião do Copom e choque monetário estrutural mensal |

Os dados pertencem às respectivas fontes e são incluídos apenas para permitir a reprodução dos resultados.

## Como citar

> MULLER, R. M. **Surpresas de política monetária e sensibilidade setorial do mercado acionário brasileiro**:
> código e dados. [*S. l.*]: GitHub, 2026. Disponível em:
> https://github.com/renatomantovanimuller/monografia-surpresas-setoriais.

Os metadados de citação também estão em [`CITATION.cff`](CITATION.cff).

## Referências

- BERNANKE, B. S.; KUTTNER, K. N. What explains the stock market's reaction to Federal Reserve policy?
  **The Journal of Finance**, v. 60, n. 3, p. 1221-1257, 2005.
- GOMES, D. B. P.; IACHAN, F. S.; RUHE, A. P.; SANTOS, C. **Monetary policy and labor markets in a developing
  economy**. Working paper, 2025.
- KUTTNER, K. N. Monetary policy surprises and interest rates: evidence from the Fed funds futures market.
  **Journal of Monetary Economics**, v. 47, n. 3, p. 523-544, 2001.
- NEFIN – CENTER FOR RESEARCH IN FINANCIAL ECONOMICS. **Methodology**: data and documentation. São Paulo:
  FEA-USP, [20--].
