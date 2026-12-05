# Metodologia e decisões

Documento de referência para auditar o que o código faz. Segue a estrutura do roteiro do orientador
(seções 3 e 4) e marca com ➕ o que foi acrescentado a ele.

## 1. Modelo de referência (roteiro, seção 3)

Retornos mensais em pontos percentuais; surpresa Sₜ em pontos percentuais (Sₜ > 0 = aperto não antecipado).

| Passo | Equação | Etapa |
|---|---|---|
| 1. Mercado | Rₘ,ₜ = aₘ + γₘ Sₜ + uₜ | 5 |
| 2. Setores | Rᵢ,ₜ = aᵢ + γᵢ Sₜ + uᵢ,ₜ | 5 |
| 3. Betas | Rᵢ,ₜ − Rf,ₜ = αᵢ + βᵢ (Rₘ,ₜ − Rf,ₜ) + εᵢ,ₜ | 4 |
| 4. Comparação | γᵢᵖʳᵉᵈ = βᵢγₘ; dᵢ = γᵢ − βᵢγₘ | 6 |

A comparação usa o beta como referência; não é um teste formal do CAPM.

## 2. Dados (roteiro, seção 4.1)

| Série | Construção | Verificação |
|---|---|---|
| Carteiras setoriais (NEFIN, ponderadas por valor) | Retorno mensal = ∏(1 + r_diário) − 1; mês com dia faltante = ausente | Só Construção tem meses ausentes (antes de fev./2007) |
| Mercado (NEFIN) | Bruto diário = (Rₘ − Rf) + Rf, depois composição; excesso mensal = Rₘ − Rf mensais | Reproduz o arquivo mensal do NEFIN (diferença < 10⁻¹⁴) |
| Taxa livre de risco (NEFIN, swap DI 30 dias) | Composição dos diários | Idem |
| Surpresa (Gomes et al., 2025) | Soma das surpresas por **mês de medição** (abertura do dia útil seguinte à reunião); zero sem reunião | 179 eventos; correlação de 0,62 com Δmeta e mesmo sinal em 95%; idêntica à série mensal dos autores |

Reuniões no último dia útil do mês (8 casos) entram no mês seguinte, quando os preços reagem.
A carteira Financeira tem menos de 5 ações entre 2003 e 2007; a amostra comum começa depois disso.

## 3. Especificações

| Nome | Período | Meses | Por quê |
|---|---|---|---|
| principal | 01/2003–12/2023 | 252 | Toda a série de surpresas |
| comum | 02/2007–12/2023 | 203 | As 7 carteiras coexistem; carteiras mais diversificadas |

## 4. Inferência

| Item | Escolha | Origem |
|---|---|---|
| Erros-padrão (Passos 1–3) | Newey-West (Bartlett), defasagem ⌊4(T/100)^(2/9)⌋; HC3 como verificação | ➕ (roteiro não especifica) |
| Teste de igualdade γ₁ = … = γ₇ | Setores empilhados, um γ por setor, erros agrupados por mês, Wald | Roteiro 4.4 |
| IC da diferença dᵢ | Bootstrap em blocos móveis de 6 meses, 9.999 réplicas, semente fixa; percentis | ➕ |
| Múltiplos testes | Holm (1979) sobre os 7 setores | ➕ |
| Teste conjunto H0: todos os dᵢ = 0 | Wald com covariância bootstrap, χ²(7) | ➕ |
| Ordenação | Spearman entre γᵢ e βᵢγₘ (7 pontos; descritivo) | Roteiro 5.4 |
| Verificação alternativa | Rᵢ − Rf = a + b(Rₘ − Rf) + δᵢSₜ | ➕ |
| Retorno excedente nos Passos 1–2 | Reportado ao lado do bruto (Tabela 5b) | ➕ |

## 5. Robustez (roteiro, seções 4.8 e 5.6)

Aplicadas às duas especificações:
1. Sem os 5 meses de maior |S|.
2. Só meses com reunião do Copom.

## 6. Referências de método

- BERNANKE, B. S.; KUTTNER, K. N. What explains the stock market's reaction to Federal Reserve policy? *Journal of Finance*, v. 60, n. 3, p. 1221-1257, 2005.
- HOLM, S. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, v. 6, n. 2, p. 65-70, 1979.
- KÜNSCH, H. R. The jackknife and the bootstrap for general stationary observations. *Annals of Statistics*, v. 17, n. 3, p. 1217-1241, 1989.
- NEWEY, W. K.; WEST, K. D. A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica*, v. 55, n. 3, p. 703-708, 1987.
