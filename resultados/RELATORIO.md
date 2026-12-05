# Relatório de resultados

Gerado em 05/12/2026 20:49 UTC · commit `3838269-modificado` · bootstrap: 9999 réplicas, blocos de 6 meses, semente 20261130.

Arquivo gerado automaticamente por `python main.py 9`. Não editar à mão.

## Especificações

- **principal**: 2003-01 a 2023-12 — Amostra completa da série de surpresas
- **comum**: 2007-02 a 2023-12 — Amostra comum: período em que as 7 carteiras coexistem (Construção começa em fev./2007)

## Dados e surpresas

![f01_surpresa_tempo](figuras/f01_surpresa_tempo.png)

![f02_histograma](figuras/f02_histograma.png)

![f03_dispersao_mercado](figuras/f03_dispersao_mercado.png)

**Tabela 1 — Estatísticas descritivas da surpresa monetária mensal**

| Estatística                               | Principal (01/2003–12/2023)   | Amostra comum (02/2007–12/2023)   |
|:------------------------------------------|:------------------------------|:----------------------------------|
| Meses                                     | 252,000                       | 203,000                           |
| Meses com reunião                         | 179,000                       | 134,000                           |
| Proporção de meses com S = 0              | 0,317                         | 0,355                             |
| Média (p.p.)                              | −0,011                        | −0,006                            |
| Desvio-padrão (p.p.)                      | 0,116                         | 0,088                             |
| Desvio-padrão, meses com reunião (p.p.)   | 0,137                         | 0,108                             |
| Mínimo                                    | −0,820                        | −0,391                            |
| Percentil 5                               | −0,185                        | −0,171                            |
| Percentil 25                              | −0,025                        | −0,021                            |
| Mediana                                   | 0,000                         | 0,000                             |
| Percentil 75                              | 0,012                         | 0,010                             |
| Percentil 95                              | 0,144                         | 0,131                             |
| Máximo                                    | 0,380                         | 0,380                             |
| Amplitude                                 | 1,200                         | 0,771                             |
| Proporção |S| ≥ 10 pb (meses com reunião) | 0,257                         | 0,231                             |

*Nota:* Surpresa em pontos percentuais; S > 0 indica aperto não antecipado. Meses sem reunião recebem S = 0.


**Tabela 2 — Maiores surpresas mensais (2003–2023)**

| Mês     | Tipo           | Reunião do Copom   | Surpresa (p.p.)   | Retorno do mercado no mês (%)   |
|:--------|:---------------|:-------------------|:------------------|:--------------------------------|
| 2009-04 | Contracionista | 29/04/2009         | 0,380             | 13,217                          |
| 2004-01 | Contracionista | 21/01/2004         | 0,360             | −2,249                          |
| 2021-10 | Contracionista | 27/10/2021         | 0,350             | −5,774                          |
| 2010-04 | Contracionista | 28/04/2010         | 0,251             | −2,972                          |
| 2014-10 | Contracionista | 29/10/2014         | 0,230             | 1,020                           |
| 2003-08 | Expansionista  | 20/08/2003         | −0,820            | 10,595                          |
| 2003-11 | Expansionista  | 19/11/2003         | −0,660            | 9,042                           |
| 2011-09 | Expansionista  | 31/08/2011         | −0,391            | −3,889                          |
| 2003-09 | Expansionista  | 17/09/2003         | −0,357            | 0,939                           |
| 2006-08 | Expansionista  | 30/08/2006         | −0,340            | −1,153                          |


**Tabela 3 — Retornos mensais e composição das carteiras**

| Especificação                   | Série               |   Meses |   Média (%) |   Desvio-padrão (%) | Mínimo (%)   |   Máximo (%) | Mín. de ações na carteira   | Meses com < 5 ações   |
|:--------------------------------|:--------------------|--------:|------------:|--------------------:|:-------------|-------------:|:----------------------------|:----------------------|
| Principal (01/2003–12/2023)     | Produtos básicos    |     252 |       1,593 |               8,238 | −21,827      |       28,664 | 3                           | 14                    |
| Principal (01/2003–12/2023)     | Construção          |     203 |       0,732 |              12,048 | −43,442      |       58,758 | 6                           | 0                     |
| Principal (01/2003–12/2023)     | Consumo             |     252 |       0,920 |               5,220 | −23,323      |       13,738 | 15                          | 0                     |
| Principal (01/2003–12/2023)     | Energia             |     252 |       1,630 |               8,487 | −35,785      |       31,053 | 6                           | 0                     |
| Principal (01/2003–12/2023)     | Financeiro          |     252 |       1,705 |               8,183 | −31,563      |       26,832 | 2                           | 49                    |
| Principal (01/2003–12/2023)     | Indústria           |     252 |       1,860 |               9,196 | −31,871      |       25,412 | 5                           | 0                     |
| Principal (01/2003–12/2023)     | Outros              |     252 |       1,541 |               6,797 | −33,977      |       18,349 | 3                           | 25                    |
| Principal (01/2003–12/2023)     | Mercado             |     252 |       1,328 |               6,134 | −28,579      |       16,979 | –                           | –                     |
| Principal (01/2003–12/2023)     | Taxa livre de risco |     252 |       0,881 |               0,363 | 0,141        |        1,991 | –                           | –                     |
| Amostra comum (02/2007–12/2023) | Produtos básicos    |     203 |       1,207 |               8,028 | −21,827      |       26,838 | 3                           | 1                     |
| Amostra comum (02/2007–12/2023) | Construção          |     203 |       0,732 |              12,048 | −43,442      |       58,758 | 6                           | 0                     |
| Amostra comum (02/2007–12/2023) | Consumo             |     203 |       0,708 |               5,084 | −23,323      |       13,738 | 23                          | 0                     |
| Amostra comum (02/2007–12/2023) | Energia             |     203 |       1,201 |               8,642 | −35,785      |       31,053 | 14                          | 0                     |
| Amostra comum (02/2007–12/2023) | Financeiro          |     203 |       1,164 |               8,243 | −31,563      |       26,832 | 5                           | 0                     |
| Amostra comum (02/2007–12/2023) | Indústria           |     203 |       1,065 |               8,853 | −31,871      |       25,412 | 6                           | 0                     |
| Amostra comum (02/2007–12/2023) | Outros              |     203 |       0,999 |               6,826 | −33,977      |       16,599 | 14                          | 0                     |
| Amostra comum (02/2007–12/2023) | Mercado             |     203 |       0,913 |               6,084 | −28,579      |       16,174 | –                           | –                     |
| Amostra comum (02/2007–12/2023) | Taxa livre de risco |     203 |       0,760 |               0,264 | 0,141        |        1,213 | –                           | –                     |

*Nota:* Carteiras setoriais do NEFIN ponderadas por valor. Construção não tem ações antes de fev./2007.



## Passo 3 — Betas

![f04_betas](figuras/f04_betas.png)

**Tabela 4 — Betas de mercado por setor (Passo 3)**

| Especificação                   | Setor            |   Beta |   EP (NW) |   IC inf. |   IC sup. | t (β = 1)   |   EP (HC3) | Alfa mensal (%)   |    R² |   Meses | Início   | Fim     |
|:--------------------------------|:-----------------|-------:|----------:|----------:|----------:|:------------|-----------:|:------------------|------:|--------:|:---------|:--------|
| Principal (01/2003–12/2023)     | Produtos básicos |  0,850 |     0,085 |     0,684 |     1,016 | −1,776      |      0,094 | 0,331             | 0,398 |     252 | 2003-01  | 2023-12 |
| Principal (01/2003–12/2023)     | Construção       |  1,513 |     0,105 |     1,308 |     1,718 | 4,900       |      0,100 | −0,259            | 0,587 |     203 | 2007-02  | 2023-12 |
| Principal (01/2003–12/2023)     | Consumo          |  0,689 |     0,041 |     0,608 |     0,769 | −7,615      |      0,036 | −0,269            | 0,653 |     252 | 2003-01  | 2023-12 |
| Principal (01/2003–12/2023)     | Energia          |  1,211 |     0,056 |     1,102 |     1,320 | 3,798       |      0,047 | 0,207             | 0,767 |     252 | 2003-01  | 2023-12 |
| Principal (01/2003–12/2023)     | Financeiro       |  1,196 |     0,045 |     1,107 |     1,284 | 4,322       |      0,040 | 0,289             | 0,805 |     252 | 2003-01  | 2023-12 |
| Principal (01/2003–12/2023)     | Indústria        |  1,191 |     0,072 |     1,050 |     1,332 | 2,661       |      0,061 | 0,446             | 0,631 |     252 | 2003-01  | 2023-12 |
| Principal (01/2003–12/2023)     | Outros           |  1,022 |     0,032 |     0,960 |     1,084 | 0,698       |      0,030 | 0,202             | 0,854 |     252 | 2003-01  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Produtos básicos |  0,806 |     0,096 |     0,617 |     0,995 | −2,017      |      0,108 | 0,323             | 0,372 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Construção       |  1,513 |     0,105 |     1,308 |     1,718 | 4,900       |      0,100 | −0,259            | 0,587 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Consumo          |  0,679 |     0,047 |     0,586 |     0,772 | −6,766      |      0,039 | −0,156            | 0,661 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Energia          |  1,236 |     0,067 |     1,105 |     1,366 | 3,534       |      0,056 | 0,252             | 0,761 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Financeiro       |  1,226 |     0,056 |     1,117 |     1,336 | 4,043       |      0,046 | 0,217             | 0,824 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Indústria        |  1,166 |     0,084 |     1,002 |     1,330 | 1,987       |      0,069 | 0,127             | 0,640 |     203 | 2007-02  | 2023-12 |
| Amostra comum (02/2007–12/2023) | Outros           |  1,034 |     0,038 |     0,960 |     1,108 | 0,908       |      0,036 | 0,080             | 0,852 |     203 | 2007-02  | 2023-12 |

*Nota:* MQO em retornos excedentes mensais; erros-padrão Newey-West; IC de 95%.



## Passos 1 e 2 — Respostas à surpresa

![f05_respostas](figuras/f05_respostas.png)

**Tabela 5 — Resposta do mercado e dos setores à surpresa (Passos 1 e 2)**

| Especificação                   | Série            | γ       |   EP (NW) | IC inf.   | IC sup.   |   p-valor |   EP (HC3) |    R² |   Meses | Efeito de 10 pb   | Efeito de 1 dp   |
|:--------------------------------|:-----------------|:--------|----------:|:----------|:----------|----------:|-----------:|------:|--------:|:------------------|:-----------------|
| Principal (01/2003–12/2023)     | Mercado          | −2,645  |     3,503 | −9,511    | 4,221     |     0,450 |      3,813 | 0,002 |     252 | −0,264            | −0,306           |
| Principal (01/2003–12/2023)     | Produtos básicos | −0,846  |     4,476 | −9,619    | 7,927     |     0,850 |      5,189 | 0,000 |     252 | −0,085            | −0,098           |
| Principal (01/2003–12/2023)     | Construção       | 8,391   |    15,334 | −21,664   | 38,445    |     0,584 |     18,462 | 0,004 |     203 | 0,839             | 0,971            |
| Principal (01/2003–12/2023)     | Consumo          | −4,044  |     3,479 | −10,862   | 2,774     |     0,245 |      3,576 | 0,008 |     252 | −0,404            | −0,468           |
| Principal (01/2003–12/2023)     | Energia          | −2,370  |     3,928 | −10,069   | 5,330     |     0,546 |      4,223 | 0,001 |     252 | −0,237            | −0,274           |
| Principal (01/2003–12/2023)     | Financeiro       | 3,595   |     4,197 | −4,631    | 11,821    |     0,392 |      4,688 | 0,003 |     252 | 0,360             | 0,416            |
| Principal (01/2003–12/2023)     | Indústria        | −10,359 |     5,235 | −20,619   | −0,099    |     0,048 |      5,962 | 0,017 |     252 | −1,036            | −1,199           |
| Principal (01/2003–12/2023)     | Outros           | −3,501  |     3,677 | −10,707   | 3,706     |     0,341 |      3,994 | 0,004 |     252 | −0,350            | −0,405           |
| Amostra comum (02/2007–12/2023) | Mercado          | 2,520   |     5,195 | −7,663    | 12,703    |     0,628 |      5,577 | 0,001 |     203 | 0,252             | 0,222            |
| Amostra comum (02/2007–12/2023) | Produtos básicos | 3,119   |     8,435 | −13,414   | 19,652    |     0,712 |      8,642 | 0,001 |     203 | 0,312             | 0,274            |
| Amostra comum (02/2007–12/2023) | Construção       | 8,391   |    15,334 | −21,664   | 38,445    |     0,584 |     18,462 | 0,004 |     203 | 0,839             | 0,738            |
| Amostra comum (02/2007–12/2023) | Consumo          | 1,835   |     4,414 | −6,817    | 10,486    |     0,678 |      4,559 | 0,001 |     203 | 0,183             | 0,161            |
| Amostra comum (02/2007–12/2023) | Energia          | 3,060   |     5,628 | −7,970    | 14,089    |     0,587 |      6,527 | 0,001 |     203 | 0,306             | 0,269            |
| Amostra comum (02/2007–12/2023) | Financeiro       | 7,322   |     5,965 | −4,368    | 19,013    |     0,220 |      6,132 | 0,006 |     203 | 0,732             | 0,644            |
| Amostra comum (02/2007–12/2023) | Indústria        | −2,784  |     7,420 | −17,327   | 11,759    |     0,708 |      8,303 | 0,001 |     203 | −0,278            | −0,245           |
| Amostra comum (02/2007–12/2023) | Outros           | 0,208   |     6,103 | −11,754   | 12,171    |     0,973 |      6,665 | 0,000 |     203 | 0,021             | 0,018            |

*Nota:* Retornos brutos mensais (%) sobre a surpresa (p.p.). Erros-padrão Newey-West; IC de 95%. Efeitos de 10 pb = 0,1·γ; de 1 dp = γ × desvio-padrão da surpresa na especificação.


**Tabela 6 — Teste de igualdade das respostas setoriais**

| Especificação                   | Retorno   | Wald   |   gl | p-valor   |   Observações |
|:--------------------------------|:----------|:-------|-----:|:----------|--------------:|
| Principal (01/2003–12/2023)     | bruto     | 33,94  |    6 | 0,0000    |          1715 |
| Principal (01/2003–12/2023)     | excedente | 34,08  |    6 | 0,0000    |          1715 |
| Amostra comum (02/2007–12/2023) | bruto     | 13,62  |    6 | 0,0342    |          1421 |
| Amostra comum (02/2007–12/2023) | excedente | 13,62  |    6 | 0,0342    |          1421 |

*Nota:* H0: γ₁ = … = γ₇. Setores empilhados, um intercepto e um γ por setor, erros agrupados por mês.



## Passo 4 — Comparação com o beta

![f06_45graus](figuras/f06_45graus.png)

**Tabela 7 — Resposta observada × implícita pelo beta (Passo 4)**

| Especificação                   | Setor            |   Meses | γᵢ observada   |    βᵢ | βᵢγₘ implícita   | Diferença   | Dif. IC inf.   | Dif. IC sup.   | p (bootstrap)   | p (Holm)   |
|:--------------------------------|:-----------------|--------:|:---------------|------:|:-----------------|:------------|:---------------|:---------------|:----------------|:-----------|
| Principal (01/2003–12/2023)     | Produtos básicos |     252 | −0,846         | 0,850 | −2,248           | 1,402       | −4,891         | 7,170          | 0,5229          | 1,0000     |
| Principal (01/2003–12/2023)     | Construção       |     203 | 8,391          | 1,513 | −4,001           | 12,392      | −12,065        | 34,976         | 0,3940          | 1,0000     |
| Principal (01/2003–12/2023)     | Consumo          |     252 | −4,044         | 0,689 | −1,821           | −2,223      | −5,041         | 1,594          | 0,2326          | 1,0000     |
| Principal (01/2003–12/2023)     | Energia          |     252 | −2,370         | 1,211 | −3,203           | 0,833       | −4,568         | 5,598          | 0,7261          | 1,0000     |
| Principal (01/2003–12/2023)     | Financeiro       |     252 | 3,595          | 1,196 | −3,162           | 6,758       | 2,568          | 10,150         | 0,0008          | 0,0056     |
| Principal (01/2003–12/2023)     | Indústria        |     252 | −10,359        | 1,191 | −3,151           | −7,208      | −11,565        | −2,033         | 0,0078          | 0,0468     |
| Principal (01/2003–12/2023)     | Outros           |     252 | −3,501         | 1,022 | −2,703           | −0,797      | −4,452         | 1,294          | 0,3940          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Produtos básicos |     203 | 3,119          | 0,806 | 2,031            | 1,088       | −9,221         | 10,714         | 0,8557          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Construção       |     203 | 8,391          | 1,513 | 3,812            | 4,579       | −14,824        | 21,227         | 0,7119          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Consumo          |     203 | 1,835          | 0,679 | 1,711            | 0,123       | −3,768         | 3,615          | 0,9561          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Energia          |     203 | 3,060          | 1,236 | 3,113            | −0,054      | −8,013         | 8,334          | 0,9787          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Financeiro       |     203 | 7,322          | 1,226 | 3,090            | 4,233       | −0,377         | 10,086         | 0,0728          | 0,4368     |
| Amostra comum (02/2007–12/2023) | Indústria        |     203 | −2,784         | 1,166 | 2,938            | −5,722      | −11,975        | −0,994         | 0,0200          | 0,1400     |
| Amostra comum (02/2007–12/2023) | Outros           |     203 | 0,208          | 1,034 | 2,606            | −2,398      | −6,890         | 1,753          | 0,2604          | 1,0000     |

*Nota:* Diferença = γᵢ − βᵢγₘ. IC de 95% e p-valores por bootstrap em blocos móveis de 6 meses (9.999 réplicas); p de Holm corrige os 7 testes.


**Tabela 8 — Mercado agregado e testes conjuntos**

| Especificação                   |   Meses | γₘ     |   EP γₘ (NW) | p γₘ   |   Wald (dif. = 0) |   gl | p (Wald)   | Spearman   | p (Spearman)   |
|:--------------------------------|--------:|:-------|-------------:|:-------|------------------:|-----:|:-----------|:-----------|:---------------|
| Principal (01/2003–12/2023)     |     252 | −2,645 |        3,503 | 0,4503 |            29,747 |    7 | 0,0001     | −0,571     | 0,1802         |
| Amostra comum (02/2007–12/2023) |     203 | 2,520  |        5,195 | 0,6277 |            19,952 |    7 | 0,0057     | 0,500      | 0,2532         |

*Nota:* Wald: H0 todas as diferenças γᵢ − βᵢγₘ = 0, covariância bootstrap, qui-quadrado com 7 gl. Spearman entre γᵢ observadas e implícitas (7 pontos, descritivo).


**Tabela 9 — Verificação: resposta além do mercado (δᵢ)**

| Especificação                   | Setor            |   β condicional | δ      |   EP (NW) | p-valor   |   Meses | p-valor (Holm)   |
|:--------------------------------|:-----------------|----------------:|:-------|----------:|:----------|--------:|:-----------------|
| Principal (01/2003–12/2023)     | Produtos básicos |           0,851 | 1,430  |     2,742 | 0,6019    |     252 | 1,0000           |
| Principal (01/2003–12/2023)     | Construção       |           1,510 | 4,569  |     9,810 | 0,6414    |     203 | 1,0000           |
| Principal (01/2003–12/2023)     | Consumo          |           0,687 | −2,175 |     1,623 | 0,1803    |     252 | 0,9015           |
| Principal (01/2003–12/2023)     | Energia          |           1,212 | 0,799  |     2,228 | 0,7198    |     252 | 1,0000           |
| Principal (01/2003–12/2023)     | Financeiro       |           1,202 | 6,739  |     1,823 | 0,0002    |     252 | 0,0015           |
| Principal (01/2003–12/2023)     | Indústria        |           1,185 | −7,257 |     2,255 | 0,0013    |     252 | 0,0077           |
| Principal (01/2003–12/2023)     | Outros           |           1,021 | −0,803 |     1,244 | 0,5187    |     252 | 1,0000           |
| Amostra comum (02/2007–12/2023) | Produtos básicos |           0,805 | 1,096  |     5,075 | 0,8290    |     203 | 1,0000           |
| Amostra comum (02/2007–12/2023) | Construção       |           1,510 | 4,569  |     9,810 | 0,6414    |     203 | 1,0000           |
| Amostra comum (02/2007–12/2023) | Consumo          |           0,679 | 0,133  |     1,831 | 0,9419    |     203 | 1,0000           |
| Amostra comum (02/2007–12/2023) | Energia          |           1,236 | −0,061 |     4,130 | 0,9882    |     203 | 1,0000           |
| Amostra comum (02/2007–12/2023) | Financeiro       |           1,224 | 4,231  |     2,600 | 0,1036    |     203 | 0,6216           |
| Amostra comum (02/2007–12/2023) | Indústria        |           1,169 | −5,735 |     2,687 | 0,0328    |     203 | 0,2297           |
| Amostra comum (02/2007–12/2023) | Outros           |           1,036 | −2,402 |     2,206 | 0,2762    |     203 | 1,0000           |

*Nota:* Rᵢ − Rf = a + b(Rₘ − Rf) + δᵢS; erros-padrão Newey-West; Holm para os 7 testes.



## Robustez amostral

![f07_robustez](figuras/f07_robustez.png)

**Tabela 11 — Robustez: mercado agregado e teste conjunto**

| Especificação                   | Variante                    |   Meses | γₘ     |   EP γₘ (NW) | p γₘ   |   Wald (dif. = 0) | p (Wald)   |
|:--------------------------------|:----------------------------|--------:|:-------|-------------:|:-------|------------------:|:-----------|
| Principal (01/2003–12/2023)     | Base                        |     252 | −2,645 |        3,503 | 0,4503 |            29,747 | 0,0001     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| |     247 | −0,872 |        4,123 | 0,8325 |            26,423 | 0,0004     |
| Principal (01/2003–12/2023)     | Só meses com reunião        |     179 | −2,614 |        3,563 | 0,4633 |            33,356 | 0,0000     |
| Amostra comum (02/2007–12/2023) | Base                        |     203 | 2,520  |        5,195 | 0,6277 |            19,952 | 0,0057     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| |     198 | −0,716 |        5,575 | 0,8978 |            18,038 | 0,0118     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        |     134 | 2,350  |        5,283 | 0,6564 |            27,700 | 0,0002     |

*Nota:* Meses excluídos (maior |S|): Principal (01/2003–12/2023): 2003-08, 2003-11, 2004-01, 2009-04, 2011-09; Amostra comum (02/2007–12/2023): 2009-04, 2009-06, 2010-04, 2011-09, 2021-10


**Tabela 10 — Robustez: diferença γᵢ − βᵢγₘ por setor**

| Especificação                   | Variante                    | Setor            |   Meses | γᵢ      |    βᵢ | Diferença   | Dif. IC inf.   | Dif. IC sup.   | p (Holm)   |
|:--------------------------------|:----------------------------|:-----------------|--------:|:--------|------:|:------------|:---------------|:---------------|:-----------|
| Principal (01/2003–12/2023)     | Base                        | Produtos básicos |     252 | −0,846  | 0,850 | 1,402       | −4,891         | 7,170          | 1,0000     |
| Principal (01/2003–12/2023)     | Base                        | Construção       |     203 | 8,391   | 1,513 | 12,392      | −12,065        | 34,976         | 1,0000     |
| Principal (01/2003–12/2023)     | Base                        | Consumo          |     252 | −4,044  | 0,689 | −2,223      | −5,041         | 1,594          | 1,0000     |
| Principal (01/2003–12/2023)     | Base                        | Energia          |     252 | −2,370  | 1,211 | 0,833       | −4,568         | 5,598          | 1,0000     |
| Principal (01/2003–12/2023)     | Base                        | Financeiro       |     252 | 3,595   | 1,196 | 6,758       | 2,568          | 10,150         | 0,0056     |
| Principal (01/2003–12/2023)     | Base                        | Indústria        |     252 | −10,359 | 1,191 | −7,208      | −11,565        | −2,033         | 0,0468     |
| Principal (01/2003–12/2023)     | Base                        | Outros           |     252 | −3,501  | 1,022 | −0,797      | −4,452         | 1,294          | 1,0000     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Produtos básicos |     247 | −1,543  | 0,842 | −0,809      | −8,291         | 8,391          | 1,0000     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Construção       |     201 | −14,618 | 1,436 | −13,366     | −25,446        | 1,438          | 0,3740     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Consumo          |     247 | −2,808  | 0,681 | −2,214      | −5,894         | 1,280          | 0,7945     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Energia          |     247 | 0,869   | 1,225 | 1,937       | −4,548         | 7,564          | 1,0000     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Financeiro       |     247 | 8,427   | 1,203 | 9,476       | 4,086          | 14,743         | 0,0014     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Indústria        |     247 | −8,686  | 1,177 | −7,659      | −14,727        | −1,629         | 0,0876     |
| Principal (01/2003–12/2023)     | Sem os 5 meses de maior |S| | Outros           |     247 | −3,174  | 1,018 | −2,286      | −6,343         | 1,485          | 0,7945     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Produtos básicos |     179 | −0,777  | 0,923 | 1,635       | −4,142         | 6,838          | 1,0000     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Construção       |     134 | 8,294   | 1,578 | 12,419      | −12,868        | 36,208         | 1,0000     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Consumo          |     179 | −4,156  | 0,692 | −2,347      | −5,406         | 1,331          | 1,0000     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Energia          |     179 | −2,337  | 1,175 | 0,735       | −4,241         | 5,433          | 1,0000     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Financeiro       |     179 | 3,745   | 1,153 | 6,757       | 3,024          | 10,123         | 0,0000     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Indústria        |     179 | −10,112 | 1,224 | −6,912      | −11,608        | −2,039         | 0,0396     |
| Principal (01/2003–12/2023)     | Só meses com reunião        | Outros           |     179 | −3,542  | 1,014 | −0,891      | −4,302         | 1,103          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Base                        | Produtos básicos |     203 | 3,119   | 0,806 | 1,088       | −9,221         | 10,714         | 1,0000     |
| Amostra comum (02/2007–12/2023) | Base                        | Construção       |     203 | 8,391   | 1,513 | 4,579       | −14,824        | 21,227         | 1,0000     |
| Amostra comum (02/2007–12/2023) | Base                        | Consumo          |     203 | 1,835   | 0,679 | 0,123       | −3,768         | 3,615          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Base                        | Energia          |     203 | 3,060   | 1,236 | −0,054      | −8,013         | 8,334          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Base                        | Financeiro       |     203 | 7,322   | 1,226 | 4,233       | −0,377         | 10,086         | 0,4368     |
| Amostra comum (02/2007–12/2023) | Base                        | Indústria        |     203 | −2,784  | 1,166 | −5,722      | −11,975        | −0,994         | 0,1400     |
| Amostra comum (02/2007–12/2023) | Base                        | Outros           |     203 | 0,208   | 1,034 | −2,398      | −6,890         | 1,753          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Produtos básicos |     198 | −2,992  | 0,783 | −2,431      | −14,866        | 11,162         | 1,0000     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Construção       |     198 | −13,419 | 1,434 | −12,392     | −24,729        | 1,000          | 0,3500     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Consumo          |     198 | −1,571  | 0,675 | −1,087      | −5,935         | 3,465          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Energia          |     198 | 1,729   | 1,254 | 2,627       | −7,677         | 12,845         | 1,0000     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Financeiro       |     198 | 6,124   | 1,233 | 7,007       | 0,682          | 13,991         | 0,2016     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Indústria        |     198 | −8,706  | 1,159 | −7,876      | −16,213        | −0,409         | 0,2292     |
| Amostra comum (02/2007–12/2023) | Sem os 5 meses de maior |S| | Outros           |     198 | −4,412  | 1,027 | −3,676      | −8,359         | 1,549          | 0,6649     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Produtos básicos |     134 | 3,012   | 0,879 | 0,945       | −8,801         | 9,546          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Construção       |     134 | 8,294   | 1,578 | 4,585       | −15,467        | 20,725         | 1,0000     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Consumo          |     134 | 1,564   | 0,692 | −0,061      | −4,244         | 3,464          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Energia          |     134 | 2,865   | 1,194 | 0,058       | −7,264         | 8,388          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Financeiro       |     134 | 7,249   | 1,178 | 4,479       | 0,353          | 9,716          | 0,1884     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Indústria        |     134 | −2,816  | 1,193 | −5,621      | −11,551        | −1,332         | 0,0742     |
| Amostra comum (02/2007–12/2023) | Só meses com reunião        | Outros           |     134 | −0,095  | 1,030 | −2,516      | −6,935         | 1,340          | 0,9081     |



## Robustez — choque estrutural × surpresa

![f08_surpresa_choque](figuras/f08_surpresa_choque.png)

![f09_choque_diferencas](figuras/f09_choque_diferencas.png)

**Tabela 16 — Estabilidade dos desvios em relação ao beta: Financeiro, Indústria e Energia**

| Especificação   | Variante                               | Setor      | Diferença (1 dp)   | p (Holm)   |
|:----------------|:---------------------------------------|:-----------|:-------------------|:-----------|
| Principal       | Surpresa — base                        | Financeiro | 0,782              | 0,0056     |
| Principal       | Surpresa — sem os 5 meses de maior |S| | Financeiro | 0,821              | 0,0014     |
| Principal       | Surpresa — só meses com reunião        | Financeiro | 0,927              | 0,0000     |
| Principal       | Choque estrutural                      | Financeiro | 0,198              | 1,0000     |
| Amostra comum   | Surpresa — base                        | Financeiro | 0,372              | 0,4368     |
| Amostra comum   | Surpresa — sem os 5 meses de maior |S| | Financeiro | 0,490              | 0,2016     |
| Amostra comum   | Surpresa — só meses com reunião        | Financeiro | 0,485              | 0,1884     |
| Amostra comum   | Choque estrutural                      | Financeiro | −0,271             | 1,0000     |
| Principal       | Surpresa — base                        | Indústria  | −0,834             | 0,0468     |
| Principal       | Surpresa — sem os 5 meses de maior |S| | Indústria  | −0,663             | 0,0876     |
| Principal       | Surpresa — só meses com reunião        | Indústria  | −0,948             | 0,0396     |
| Principal       | Choque estrutural                      | Indústria  | −0,355             | 1,0000     |
| Amostra comum   | Surpresa — base                        | Indústria  | −0,503             | 0,1400     |
| Amostra comum   | Surpresa — sem os 5 meses de maior |S| | Indústria  | −0,551             | 0,2292     |
| Amostra comum   | Surpresa — só meses com reunião        | Indústria  | −0,608             | 0,0742     |
| Amostra comum   | Choque estrutural                      | Indústria  | −0,231             | 1,0000     |
| Principal       | Surpresa — base                        | Energia    | 0,096              | 1,0000     |
| Principal       | Surpresa — sem os 5 meses de maior |S| | Energia    | 0,168              | 1,0000     |
| Principal       | Surpresa — só meses com reunião        | Energia    | 0,101              | 1,0000     |
| Principal       | Choque estrutural                      | Energia    | 0,496              | 0,1246     |
| Amostra comum   | Surpresa — base                        | Energia    | −0,005             | 1,0000     |
| Amostra comum   | Surpresa — sem os 5 meses de maior |S| | Energia    | 0,184              | 1,0000     |
| Amostra comum   | Surpresa — só meses com reunião        | Energia    | 0,006              | 1,0000     |
| Amostra comum   | Choque estrutural                      | Energia    | 0,710              | 0,0028     |

*Nota:* Desvio dᵢ = γᵢ − βᵢγₘ por 1 dp do regressor da variante; p de Holm sobre os 7 setores. Financeiro e Indústria só se afastam do beta com a surpresa e na especificação principal; com o choque estrutural, que incorpora as inovações de inflação, atividade, câmbio e crédito do mês, os dois desvios desaparecem, e Energia passa a se destacar.


**Tabela 12 — Propriedades da surpresa e do choque estrutural**

| Especificação                   | Medida            |   Meses | Média   |   Desvio-padrão | Mínimo   |   Máximo | Autocorrelação (1)   | % de meses = 0   |   Corr. surpresa × choque |
|:--------------------------------|:------------------|--------:|:--------|----------------:|:---------|---------:|:---------------------|:-----------------|--------------------------:|
| Principal (06/2003–12/2023)     | Surpresa          |     247 | −0,013  |           0,116 | −0,820   |    0,380 | 0,093                | 32,4             |                     0,306 |
| Principal (06/2003–12/2023)     | Choque estrutural |     247 | 0,000   |           0,692 | −3,328   |    2,006 | −0,041               | 0,0              |                     0,306 |
| Amostra comum (02/2007–12/2023) | Surpresa          |     203 | −0,006  |           0,088 | −0,391   |    0,380 | 0,067                | 35,5             |                     0,167 |
| Amostra comum (02/2007–12/2023) | Choque estrutural |     203 | −0,003  |           0,630 | −2,291   |    2,006 | −0,197               | 0,0              |                     0,167 |

*Nota:* Mesma amostra de meses para as duas medidas: a especificação principal começa em 06/2003, primeiro mês do choque estrutural. Unidades: surpresa em p.p.; choque = choque que eleva a Selic em 0,25 p.p. no impacto.


**Tabela 15 — Mercado agregado e testes conjuntos: surpresa × choque estrutural**

| Especificação                   | Medida            |   Meses | γₘ     |   EP γₘ (NW) | p γₘ   |   Wald (igualdade) | p (igualdade)   |   Wald (dif. = 0) | p (dif. = 0)   |
|:--------------------------------|:------------------|--------:|:-------|-------------:|:-------|-------------------:|:----------------|------------------:|:---------------|
| Principal (06/2003–12/2023)     | Surpresa          |     247 | −3,056 |        3,472 | 0,3787 |             38,281 | 0,0000          |            31,017 | 0,0001         |
| Principal (06/2003–12/2023)     | Choque estrutural |     247 | 0,280  |        0,534 | 0,6008 |              8,140 | 0,2280          |            12,006 | 0,1004         |
| Amostra comum (02/2007–12/2023) | Surpresa          |     203 | 2,520  |        5,195 | 0,6277 |             13,622 | 0,0342          |            19,952 | 0,0057         |
| Amostra comum (02/2007–12/2023) | Choque estrutural |     203 | 0,117  |        0,593 | 0,8431 |             19,608 | 0,0033          |            28,769 | 0,0002         |

*Nota:* Igualdade: H0 γ₁ = … = γ₇ (setores empilhados, erros agrupados por mês, 6 gl). Dif. = 0: H0 todos os γᵢ − βᵢγₘ = 0 (covariância bootstrap, 7 gl).


**Tabela 14 — Desvio em relação ao beta (Passo 4): surpresa × choque estrutural**

| Especificação                   | Medida            | Setor            |   Meses | γᵢ      |    βᵢ | βᵢγₘ   | Diferença   | Diferença (1 dp)   | IC inf. (1 dp)   | IC sup. (1 dp)   | p (bootstrap)   | p (Holm)   |
|:--------------------------------|:------------------|:-----------------|--------:|:--------|------:|:-------|:------------|:-------------------|:-----------------|:-----------------|:----------------|:-----------|
| Principal (06/2003–12/2023)     | Surpresa          | Produtos básicos |     247 | −0,372  | 0,865 | −2,643 | 2,271       | 0,264              | −0,599           | 0,932            | 0,4952          | 1,0000     |
| Principal (06/2003–12/2023)     | Surpresa          | Construção       |     203 | 8,391   | 1,513 | −4,623 | 13,014      | 1,510              | −1,398           | 3,921            | 0,4082          | 1,0000     |
| Principal (06/2003–12/2023)     | Surpresa          | Consumo          |     247 | −4,554  | 0,681 | −2,080 | −2,474      | −0,287             | −0,557           | 0,234            | 0,3692          | 1,0000     |
| Principal (06/2003–12/2023)     | Surpresa          | Energia          |     247 | −3,013  | 1,206 | −3,686 | 0,673       | 0,078              | −0,631           | 0,638            | 0,9537          | 1,0000     |
| Principal (06/2003–12/2023)     | Surpresa          | Financeiro       |     247 | 2,802   | 1,196 | −3,654 | 6,456       | 0,749              | 0,234            | 1,123            | 0,0024          | 0,0168     |
| Principal (06/2003–12/2023)     | Surpresa          | Indústria        |     247 | −10,831 | 1,206 | −3,685 | −7,146      | −0,829             | −1,257           | −0,138           | 0,0172          | 0,1032     |
| Principal (06/2003–12/2023)     | Surpresa          | Outros           |     247 | −4,376  | 1,022 | −3,123 | −1,253      | −0,145             | −0,568           | 0,145            | 0,3114          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Produtos básicos |     247 | 0,493   | 0,865 | 0,242  | 0,251       | 0,174              | −0,492           | 1,047            | 0,5841          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Construção       |     203 | 1,050   | 1,513 | 0,423  | 0,627       | 0,434              | −1,224           | 1,816            | 0,6869          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Consumo          |     247 | −0,174  | 0,681 | 0,190  | −0,365      | −0,252             | −0,618           | 0,170            | 0,2952          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Energia          |     247 | 1,055   | 1,206 | 0,337  | 0,717       | 0,496              | 0,084            | 0,923            | 0,0178          | 0,1246     |
| Principal (06/2003–12/2023)     | Choque estrutural | Financeiro       |     247 | 0,620   | 1,196 | 0,334  | 0,286       | 0,198              | −0,546           | 0,651            | 0,8739          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Indústria        |     247 | −0,177  | 1,206 | 0,337  | −0,514      | −0,355             | −0,880           | 0,419            | 0,4738          | 1,0000     |
| Principal (06/2003–12/2023)     | Choque estrutural | Outros           |     247 | 0,170   | 1,022 | 0,286  | −0,116      | −0,080             | −0,380           | 0,190            | 0,5721          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Produtos básicos |     203 | 3,119   | 0,806 | 2,031  | 1,088       | 0,096              | −0,811           | 0,942            | 0,8557          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Construção       |     203 | 8,391   | 1,513 | 3,812  | 4,579       | 0,403              | −1,304           | 1,867            | 0,7119          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Consumo          |     203 | 1,835   | 0,679 | 1,711  | 0,123       | 0,011              | −0,331           | 0,318            | 0,9561          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Energia          |     203 | 3,060   | 1,236 | 3,113  | −0,054      | −0,005             | −0,705           | 0,733            | 0,9787          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Financeiro       |     203 | 7,322   | 1,226 | 3,090  | 4,233       | 0,372              | −0,033           | 0,887            | 0,0728          | 0,4368     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Indústria        |     203 | −2,784  | 1,166 | 2,938  | −5,722      | −0,503             | −1,053           | −0,087           | 0,0200          | 0,1400     |
| Amostra comum (02/2007–12/2023) | Surpresa          | Outros           |     203 | 0,208   | 1,034 | 2,606  | −2,398      | −0,211             | −0,606           | 0,154            | 0,2604          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Produtos básicos |     203 | 0,866   | 0,806 | 0,095  | 0,771       | 0,485              | −0,331           | 1,330            | 0,2470          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Construção       |     203 | 1,050   | 1,513 | 0,178  | 0,872       | 0,549              | −0,600           | 1,750            | 0,3316          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Consumo          |     203 | −0,398  | 0,679 | 0,080  | −0,478      | −0,301             | −0,746           | 0,099            | 0,1596          | 0,9577     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Energia          |     203 | 1,273   | 1,236 | 0,145  | 1,128       | 0,710              | 0,281            | 1,151            | 0,0004          | 0,0028     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Financeiro       |     203 | −0,286  | 1,226 | 0,144  | −0,430      | −0,271             | −0,748           | 0,200            | 0,2598          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Indústria        |     203 | −0,230  | 1,166 | 0,137  | −0,367      | −0,231             | −0,966           | 0,445            | 0,4930          | 1,0000     |
| Amostra comum (02/2007–12/2023) | Choque estrutural | Outros           |     203 | −0,196  | 1,034 | 0,121  | −0,318      | −0,200             | −0,510           | 0,120            | 0,2140          | 1,0000     |

*Nota:* Diferença = γᵢ − βᵢγₘ, nas unidades do regressor e por 1 dp. IC e p-valores por bootstrap em blocos móveis de 6 meses (9.999 réplicas); Holm para os 7 testes de cada medida.


**Tabela 13 — Respostas do mercado e dos setores: surpresa × choque estrutural**

| Especificação                   | Série            | Medida            | γ       |   EP (NW) | p-valor   | Efeito de 1 dp   | IC inf. (1 dp)   | IC sup. (1 dp)   |   Meses |
|:--------------------------------|:-----------------|:------------------|:--------|----------:|:----------|:-----------------|:-----------------|:-----------------|--------:|
| Principal (06/2003–12/2023)     | Mercado          | Surpresa          | −3,056  |     3,472 | 0,3787    | −0,355           | −1,144           | 0,435            |     247 |
| Principal (06/2003–12/2023)     | Produtos básicos | Surpresa          | −0,372  |     4,579 | 0,9352    | −0,043           | −1,085           | 0,998            |     247 |
| Principal (06/2003–12/2023)     | Construção       | Surpresa          | 8,391   |    15,334 | 0,5843    | 0,974            | −2,514           | 4,462            |     203 |
| Principal (06/2003–12/2023)     | Consumo          | Surpresa          | −4,554  |     3,442 | 0,1858    | −0,528           | −1,311           | 0,254            |     247 |
| Principal (06/2003–12/2023)     | Energia          | Surpresa          | −3,013  |     3,809 | 0,4290    | −0,350           | −1,216           | 0,517            |     247 |
| Principal (06/2003–12/2023)     | Financeiro       | Surpresa          | 2,802   |     4,032 | 0,4872    | 0,325            | −0,592           | 1,242            |     247 |
| Principal (06/2003–12/2023)     | Indústria        | Surpresa          | −10,831 |     5,272 | 0,0399    | −1,257           | −2,456           | −0,058           |     247 |
| Principal (06/2003–12/2023)     | Outros           | Surpresa          | −4,376  |     3,578 | 0,2213    | −0,508           | −1,322           | 0,306            |     247 |
| Principal (06/2003–12/2023)     | Mercado          | Choque estrutural | 0,280   |     0,534 | 0,6008    | 0,193            | −0,531           | 0,918            |     247 |
| Principal (06/2003–12/2023)     | Produtos básicos | Choque estrutural | 0,493   |     0,659 | 0,4539    | 0,341            | −0,552           | 1,234            |     247 |
| Principal (06/2003–12/2023)     | Construção       | Choque estrutural | 1,050   |     1,388 | 0,4495    | 0,726            | −1,156           | 2,609            |     203 |
| Principal (06/2003–12/2023)     | Consumo          | Choque estrutural | −0,174  |     0,479 | 0,7161    | −0,121           | −0,770           | 0,529            |     247 |
| Principal (06/2003–12/2023)     | Energia          | Choque estrutural | 1,055   |     0,730 | 0,1483    | 0,730            | −0,260           | 1,719            |     247 |
| Principal (06/2003–12/2023)     | Financeiro       | Choque estrutural | 0,620   |     0,754 | 0,4109    | 0,429            | −0,594           | 1,452            |     247 |
| Principal (06/2003–12/2023)     | Indústria        | Choque estrutural | −0,177  |     0,880 | 0,8411    | −0,122           | −1,316           | 1,072            |     247 |
| Principal (06/2003–12/2023)     | Outros           | Choque estrutural | 0,170   |     0,582 | 0,7707    | 0,117            | −0,671           | 0,906            |     247 |
| Amostra comum (02/2007–12/2023) | Mercado          | Surpresa          | 2,520   |     5,195 | 0,6277    | 0,222            | −0,674           | 1,117            |     203 |
| Amostra comum (02/2007–12/2023) | Produtos básicos | Surpresa          | 3,119   |     8,435 | 0,7115    | 0,274            | −1,180           | 1,729            |     203 |
| Amostra comum (02/2007–12/2023) | Construção       | Surpresa          | 8,391   |    15,334 | 0,5843    | 0,738            | −1,906           | 3,382            |     203 |
| Amostra comum (02/2007–12/2023) | Consumo          | Surpresa          | 1,835   |     4,414 | 0,6777    | 0,161            | −0,600           | 0,922            |     203 |
| Amostra comum (02/2007–12/2023) | Energia          | Surpresa          | 3,060   |     5,628 | 0,5867    | 0,269            | −0,701           | 1,239            |     203 |
| Amostra comum (02/2007–12/2023) | Financeiro       | Surpresa          | 7,322   |     5,965 | 0,2196    | 0,644            | −0,384           | 1,672            |     203 |
| Amostra comum (02/2007–12/2023) | Indústria        | Surpresa          | −2,784  |     7,420 | 0,7075    | −0,245           | −1,524           | 1,034            |     203 |
| Amostra comum (02/2007–12/2023) | Outros           | Surpresa          | 0,208   |     6,103 | 0,9728    | 0,018            | −1,034           | 1,071            |     203 |
| Amostra comum (02/2007–12/2023) | Mercado          | Choque estrutural | 0,117   |     0,593 | 0,8431    | 0,074            | −0,658           | 0,806            |     203 |
| Amostra comum (02/2007–12/2023) | Produtos básicos | Choque estrutural | 0,866   |     0,744 | 0,2449    | 0,545            | −0,374           | 1,464            |     203 |
| Amostra comum (02/2007–12/2023) | Construção       | Choque estrutural | 1,050   |     1,388 | 0,4495    | 0,661            | −1,052           | 2,374            |     203 |
| Amostra comum (02/2007–12/2023) | Consumo          | Choque estrutural | −0,398  |     0,466 | 0,3926    | −0,251           | −0,826           | 0,324            |     203 |
| Amostra comum (02/2007–12/2023) | Energia          | Choque estrutural | 1,273   |     0,905 | 0,1597    | 0,801            | −0,316           | 1,918            |     203 |
| Amostra comum (02/2007–12/2023) | Financeiro       | Choque estrutural | −0,286  |     0,937 | 0,7599    | −0,180           | −1,336           | 0,976            |     203 |
| Amostra comum (02/2007–12/2023) | Indústria        | Choque estrutural | −0,230  |     0,854 | 0,7875    | −0,145           | −1,199           | 0,909            |     203 |
| Amostra comum (02/2007–12/2023) | Outros           | Choque estrutural | −0,196  |     0,657 | 0,7649    | −0,124           | −0,934           | 0,687            |     203 |

*Nota:* Retornos brutos mensais (%). Erros-padrão Newey-West. Efeito de 1 dp = γ × desvio-padrão do regressor na amostra. Mesma amostra de meses para as duas medidas: a especificação principal começa em 06/2003, primeiro mês do choque estrutural. Unidades: surpresa em p.p.; choque = choque que eleva a Selic em 0,25 p.p. no impacto.


## Integridade dos dados brutos

| Arquivo | SHA-256 |
|---|---|
| `7_portfolios_sorted_by_industry.xls` | `07cb3372146fdccc4b1ccfe691f37a1f97492182f7bce3a5209e517d7aa86665` |
| `Gomesetal2025_shock.csv` | `a269d7e908b23b6c5d76e468ef9b926004b8ff139c0a10eb5f75c032d5f616b7` |
| `Gomesetal2025_surprise.csv` | `c5f37faa42ddaa87179c476bfb85d7f15579588a31677f1b9e5d8dd1b584641c` |
| `nefin_factors.csv` | `6d6b60351c119238aa8767da05ad4566966442d511e73210b58c04007c64e813` |
| `nefin_factors_monthly.csv` | `1dc5f269923ba516ac4de654a61827a87f297e244311a5dfb0938c2b97d05993` |

## Ambiente

| Pacote | Versão |
|---|---|
| python | 3.13.18 |
| pandas | 3.0.5 |
| numpy | 2.5.3 |
| statsmodels | 0.15.0 |
| scipy | 1.18.1 |
| matplotlib | 3.11.2 |
| PyYAML | 6.0.3 |
| xlrd | 2.0.2 |
