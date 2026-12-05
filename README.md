# Surpresas de política monetária e sensibilidade setorial da B3

Código, dados e resultados da monografia de graduação em Economia (FEA-RP/USP) que adapta ao Brasil o
exercício setorial de Bernanke e Kuttner (2005): os setores que mais reagem a surpresas do Copom são os
de maior beta de mercado?

Tudo é reproduzível a partir dos dados brutos com um único ponto de entrada, `main.py`, e cada execução
deixa um registro de auditoria.

## Como rodar

```bash
pip install -r requirements.txt

python main.py              # menu: lista as etapas e pergunta quais rodar
python main.py --listar     # estado de cada etapa (última execução, entradas disponíveis)
python main.py 1-3          # roda as etapas 1 a 3
python main.py 6            # roda só a etapa 6
python main.py --tudo       # roda as etapas 1 a 9
python main.py --verificar  # confere o hash dos dados brutos e roda os testes de integridade
```

Python 3.11 ou superior. Funciona em Windows, macOS e Linux.

## Etapas

| # | Etapa | Gera |
|---|---|---|
| 1 | Retornos mensais do NEFIN (diário → mensal) e validação contra o arquivo mensal publicado | `data/processed/retornos_mensais.csv`, `n_acoes_mensal.csv` |
| 2 | Séries mensais de surpresa e de choque estrutural (Gomes et al., 2025): 179 eventos, sinal, agregação | `data/processed/surpresa_mensal.csv`, `surpresa_eventos.csv` |
| 3 | Base mensal e estatísticas descritivas | Tabelas 1–3, Figuras 1–3 |
| 4 | Passo 3: betas de mercado | Tabela 4, Figura 4 |
| 5 | Passos 1 e 2: resposta do mercado e dos setores; teste de igualdade | Tabelas 5–6, Figura 5 |
| 6 | Passo 4: resposta observada × implícita pelo beta (bootstrap) | Tabelas 7–9, Figura 6 |
| 7 | Robustez amostral: sem as 5 maiores surpresas; só meses com reunião | Tabelas 10–11, Figura 7 |
| 8 | Robustez: choque monetário estrutural (proxy-SVAR) no lugar da surpresa | Tabelas 12–15, Figuras 8–9 |
| 9 | Relatório consolidado | `resultados/RELATORIO.md` |

Cada etapa confere se suas entradas existem e informa qual etapa rodar antes, se faltar algo.
Todas as etapas de estimação rodam as duas especificações definidas em `config.yaml`:
**principal** (jan./2003–dez./2023, 252 meses) e **amostra comum** (fev./2007–dez./2023, 203 meses,
período em que as 7 carteiras coexistem). A fundamentação de cada passo está em `METODOLOGIA.md`.

## Estrutura

```
├── main.py                      ponto de entrada (menu e linha de comando)
├── config.yaml                  todas as escolhas: amostras, robustez, bootstrap, IC
├── METODOLOGIA.md               estratégia empírica, dados, inferência e robustez
├── data/
│   ├── raw/                     dados originais, nunca editados (+ SHA256SUMS.txt e FONTES.md)
│   └── processed/               séries geradas pelas etapas 1–3
├── src/monografia/
│   ├── config.py                caminhos e leitura do config
│   ├── dados.py                 base mensal analítica
│   ├── estatistica.py           MQO com Newey-West, bootstrap em blocos, Holm
│   ├── comparacao.py            Passo 4 (γᵢ × βᵢγₘ) com inferência por bootstrap
│   ├── saidas.py                tabelas (CSV + Markdown pt-BR) e estilo das figuras
│   ├── registro.py              trilha de auditoria
│   └── etapas/e01 … e09         uma etapa por arquivo
├── tests/test_integridade.py    testes das transformações de dados
└── resultados/
    ├── tabelas/                 cada tabela em .csv (valores completos) e .md (formatada)
    ├── figuras/                 PNG em 300 dpi
    ├── logs/                    um JSON por execução de etapa
    └── RELATORIO.md             todas as tabelas e figuras em um só lugar
```

## Auditoria

- **Dados brutos imutáveis:** `data/raw/SHA256SUMS.txt` registra o hash de cada arquivo; `FONTES.md`
  registra URL e data de download.
- **Validações automáticas:** a agregação mensal reproduz o arquivo mensal do NEFIN (diferença < 10⁻¹⁴);
  a série de surpresas reconstruída é idêntica à publicada pelos autores; o número de eventos (179) e a
  convenção de sinal são conferidos. As etapas param com erro se alguma validação falhar.
- **Registro por execução:** `resultados/logs/AAAAMMDDTHHMMSSZ_<etapa>.json` guarda início e fim, commit
  do Git, hash do `config.yaml`, hash de cada entrada e saída, resumo numérico e versões dos pacotes.
- **Nada editado à mão:** tabelas, figuras e relatório saem do código. Para mudar um resultado, muda-se
  o `config.yaml` ou o código, e o histórico do Git mostra a alteração.

## Dados

- **NEFIN/FEA-USP:** carteiras setoriais (ponderadas por valor), fator de mercado e taxa livre de risco.
  https://nefin.com.br
- **Gomes, Iachan, Ruhe e Santos (2025):** surpresas monetárias por reunião do Copom, medidas no
  contrato futuro de DI, e choque monetário estrutural mensal identificado por proxy-SVAR.
  https://sites.google.com/view/anapaularuhe/research
