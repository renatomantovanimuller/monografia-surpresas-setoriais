# Fontes dos dados brutos

Arquivos mantidos exatamente como baixados. A integridade é verificada por `SHA256SUMS.txt`
(`python main.py --verificar` ou `sha256sum -c SHA256SUMS.txt` nesta pasta).

| Arquivo | Origem | Baixado em (UTC) | Conteúdo |
|---|---|---|---|
| `7_portfolios_sorted_by_industry.xls` | https://nefin.com.br/nefindata/portfolios/7_portfolios_sorted_by_industry.xls (página: https://nefin.com.br/data/portfolios/) | 2026-11-30 18:34 | Retornos diários das 7 carteiras setoriais do NEFIN, ponderadas por valor e igualmente ponderadas; número de ações por carteira |
| `nefin_factors.csv` | https://nefin.com.br/nefindata/risk-factors/nefin_factors.csv (página: https://nefin.com.br/data/risk-factors/) | 2026-11-30 18:34 | Fatores diários: `Rm_minus_Rf` (mercado em excesso) e `Risk_Free` (swap DI 30 dias) |
| `nefin_factors_monthly.csv` | https://nefin.com.br/nefindata/risk-factors/nefin_factors_monthly.csv | 2026-11-30 18:34 | Versão mensal dos fatores; usada apenas para validar a agregação diária → mensal |
| `Gomesetal2025_surprise.csv` | https://anapaularuhe.github.io/LatestVersions/Gomesetal2025_surprise.csv (página: https://sites.google.com/view/anapaularuhe/research) | 2026-11-30 19:43 | Surpresa monetária por reunião do Copom (p.p.): `meeting_date`, `date` (dia da medição), `dtarget`, `surprise` |
| `Gomesetal2025_shock.csv` | https://anapaularuhe.github.io/LatestVersions/Gomesetal2025_shock.csv | 2026-11-30 19:43 | Série mensal dos autores (`surprise` e `shock`, 2003-06 a 2023-12): `surprise` valida a agregação; `shock` é a medida alternativa da robustez |

Referências:
- NEFIN — Núcleo de Pesquisa em Economia Financeira, FEA-USP. Metodologia: https://nefin.com.br/nefindata/methodology/nefin_methodology.pdf
- GOMES, D. B. P.; IACHAN, F. S.; RUHE, A. P.; SANTOS, C. *Monetary Policy and Labor Markets in a Developing Economy*. Working paper, dez. 2025.
