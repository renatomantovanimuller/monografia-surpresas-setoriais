# Metodologia

Este documento descreve a estratégia empírica da monografia e a correspondência entre cada elemento
do método e o código que o implementa. As equações, as decisões de tratamento de dados e os
procedimentos de inferência são apresentados na ordem em que entram na análise.

## 1. Estratégia empírica

A questão é se a heterogeneidade das respostas setoriais do mercado acionário brasileiro a surpresas
de política monetária reflete apenas diferenças de exposição ao risco de mercado ou se há sensibilidade
setorial específica à política monetária. A estratégia adapta o exercício setorial de Bernanke e Kuttner
(2005) a dados mensais e se organiza em quatro passos. Retornos são medidos em pontos percentuais ao mês
e a surpresa $S_t$ em pontos percentuais, com $S_t > 0$ indicando aperto não antecipado.

**Passo 1: resposta do mercado.**

$$R_{m,t} = a_m + \gamma_m S_t + u_t$$

**Passo 2: resposta de cada setor** $i = 1, \dots, 7$.

$$R_{i,t} = a_i + \gamma_i S_t + u_{i,t}$$

**Passo 3: exposição ao risco de mercado.** O beta é estimado em retornos excedentes, na mesma amostra
dos passos anteriores:

$$R_{i,t} - R_{f,t} = \alpha_i + \beta_i \left(R_{m,t} - R_{f,t}\right) + \varepsilon_{i,t}$$

**Passo 4: resposta implícita pelo beta.** Se a política monetária afetasse os setores apenas por meio
do mercado agregado, a resposta de cada setor seria proporcional à sua exposição, $\gamma_i^{\beta} = \beta_i\gamma_m$.
O objeto de interesse é o desvio

$$d_i = \gamma_i - \beta_i\gamma_m ,$$

que mede a parcela da resposta setorial não explicada pelo beta. O teste é de consistência entre as
respostas observadas e a referência dada pela exposição ao mercado, e não um teste formal do CAPM.

Como verificação, estima-se também a regressão condicional

$$R_{i,t} - R_{f,t} = a_i + b_i \left(R_{m,t} - R_{f,t}\right) + \delta_i S_t + e_{i,t},$$

em que $\delta_i$ capta a resposta à surpresa além do que o setor herda do mercado no mesmo mês.

| Elemento | Implementação |
|---|---|
| Passos 1 e 2, teste de igualdade | `etapas/e05_respostas.py` |
| Passo 3 | `etapas/e04_betas.py` |
| Passo 4 e regressão condicional | `comparacao.py`, `etapas/e06_comparacao.py` |

## 2. Dados

### 2.1 Retornos setoriais e de mercado

Os retornos vêm do Núcleo de Pesquisa em Economia Financeira da FEA-USP (NEFIN): sete carteiras
setoriais ponderadas por valor de mercado, o fator de mercado e a taxa livre de risco (swap DI-pré de
30 dias). Os dados são diários e foram agregados ao mês por composição,

$$R_{i,\text{mês}} = \prod_{d \in \text{mês}} \left(1 + r_{i,d}\right) - 1,$$

e o mês é tratado como ausente se faltar qualquer dia. O retorno bruto diário do mercado é obtido por
$(R_m - R_f) + R_f$ antes da composição, e o excesso mensal é a diferença entre os retornos mensais
compostos de mercado e de taxa livre de risco; compor diretamente o excesso diário produziria outra
grandeza. A agregação reproduz o arquivo mensal publicado pelo NEFIN com diferença máxima inferior
a $10^{-14}$, verificada a cada execução.

A carteira de Construção só tem dados a partir de fevereiro de 2007. A carteira Financeira tem menos de
cinco ações entre 2003 e 2007, o que torna seu retorno nesse período pouco diversificado.

### 2.2 Surpresa de política monetária

A medida principal é a série de surpresas de Gomes, Iachan, Ruhe e Santos (2025), obtida pela
identificação de alta frequência (Kuttner, 2001; Gürkaynak, Sack e Swanson, 2005): a variação da taxa
do contrato futuro de DI entre o fechamento anterior à decisão do Copom e a abertura do dia útil
seguinte. A janela estreita isola a informação revelada pelo anúncio, de modo que a variação pode ser
atribuída à política monetária e não a outras notícias.

As surpresas por reunião (179 eventos entre 2003 e 2023) são somadas pelo mês em que os preços reagem,
que é o mês da medição e não necessariamente o da reunião: as oito reuniões realizadas no último dia
útil de um mês entram no mês seguinte. Meses sem reunião recebem $S_t = 0$. A série reconstruída é
idêntica à série mensal publicada pelos autores. A convenção de sinal foi verificada: a correlação entre
a surpresa e a variação da meta da Selic na reunião é 0,62 e ambas têm o mesmo sinal em 95% dos eventos.

| Elemento | Implementação |
|---|---|
| Agregação dos retornos e validação | `etapas/e01_retornos.py` |
| Surpresa mensal, choque estrutural e verificações | `etapas/e02_surpresa.py` |
| Base analítica | `dados.py`, `etapas/e03_descritivas.py` |

## 3. Especificações amostrais

| Especificação | Período | Meses | Justificativa |
|---|---|---|---|
| Principal | 01/2003–12/2023 | 252 | Toda a série de surpresas disponível |
| Amostra comum | 02/2007–12/2023 | 203 | Período em que as sete carteiras coexistem; carteira Financeira diversificada |

Todos os passos são estimados nas duas especificações. Na principal, os coeficientes da carteira de
Construção usam os meses disponíveis (203).

## 4. Inferência

| Procedimento | Escolha |
|---|---|
| Erros-padrão dos Passos 1 a 3 | Newey e West (1987), núcleo de Bartlett, defasagem $\lfloor 4(T/100)^{2/9} \rfloor$; HC3 como verificação |
| Igualdade das respostas, $H_0: \gamma_1 = \dots = \gamma_7$ | Setores empilhados, um intercepto e um $\gamma$ por setor, erros agrupados por mês, teste de Wald com 6 graus de liberdade |
| Incerteza de $d_i$ | Bootstrap em blocos móveis (Künsch, 1989) de 6 meses, 9.999 réplicas, semente fixa; reamostra linhas inteiras da base, o que preserva a correlação entre setores e a dependência temporal; intervalos por percentis |
| Comparações múltiplas | Correção de Holm (1979) sobre os sete setores |
| Teste conjunto $H_0: d_1 = \dots = d_7 = 0$ | Wald com a matriz de covariância do bootstrap, $\chi^2(7)$ |
| Ordenação | Correlação de Spearman entre $\gamma_i$ e $\beta_i\gamma_m$ (sete pontos; descritiva) |

O bootstrap é necessário porque $d_i$ combina três estimadores obtidos em regressões distintas sobre
os mesmos meses; a reamostragem conjunta incorpora suas covariâncias sem recorrer ao método delta.

## 5. Robustez

### 5.1 Robustez amostral

Aplicada às duas especificações:

1. exclusão dos cinco meses de maior $|S_t|$, para verificar se os resultados dependem de poucos
   episódios;
2. restrição aos meses com reunião do Copom, para eliminar os zeros estruturais da série mensal.

Implementação: `etapas/e07_robustez.py`.

### 5.2 Medida alternativa: choque monetário estrutural

**Construção.** Gomes et al. (2025) também publicam um choque monetário mensal identificado por
instrumentos externos num VAR estrutural (*proxy-SVAR*; Stock e Watson, 2018; Mertens e Ravn, 2013;
Gertler e Karadi, 2015). O VAR mensal, com cinco defasagens, inclui a taxa Selic, o IPCA, o IBC-Br, a
taxa de desemprego, a taxa de câmbio R\$/US\$ e a razão crédito/PIB, e usa a surpresa de alta
frequência como instrumento para a inovação da Selic (estatística F do primeiro estágio de 19,2). Sendo
$u_t$ o vetor de inovações de forma reduzida, $\Sigma$ sua matriz de covariância e $s$ a coluna da matriz
de impacto associada à política monetária, o choque é recuperado por

$$\varepsilon_t = \frac{s'\Sigma^{-1}u_t}{s'\Sigma^{-1}s},$$

normalizado de modo que um choque unitário eleve a Selic em 0,25 p.p. no impacto. A série está
disponível de junho de 2003 a dezembro de 2023.

**Diferença conceitual em relação à surpresa.** As duas medidas respondem a perguntas distintas.

- A surpresa mede a notícia revelada pelo anúncio do Copom, numa janela de um dia. Por construção, ela é
  ortogonal ao que o mercado já sabia antes da decisão, mas reflete tudo o que o anúncio comunica:
  a revisão da trajetória esperada da Selic e, possivelmente, a informação que o banco central transmite
  sobre sua avaliação da economia (efeito informação; Nakamura e Steinsson, 2018; Jarociński e Karadi,
  2020). É zero nos meses sem reunião.
- O choque estrutural é a inovação mensal do sistema macroeconômico atribuída à política monetária. A
  expressão acima mostra que ele é uma combinação linear das inovações de **todas** as variáveis do VAR
  no mês, condicionais à sua própria história: surpresas de inflação, de atividade, de câmbio e de
  crédito entram em $\varepsilon_t$ na medida em que se movem na direção identificada como política
  monetária. O choque é definido em todos os meses e incorpora a dinâmica de um mês inteiro, e não
  apenas a janela do anúncio.

A surpresa é, portanto, a medida mais limpa da notícia de política monetária, e o choque é a medida
mais próxima do conceito de choque estrutural da macroeconomia, ao custo de misturar ao sinal de
política as inovações macroeconômicas do mês. Na amostra, a correlação entre as duas é 0,31 na
especificação principal e 0,17 na amostra comum.

**Implicações para a leitura dos resultados.** Se a sensibilidade de um setor se deve à notícia
contida no anúncio, por exemplo, à reavaliação da margem financeira dos bancos ou do custo de capital
da indústria no dia da decisão, ela deve aparecer com a surpresa e enfraquecer com o choque, cujo
conteúdo inclui movimentos de inflação e câmbio sem relação com o anúncio. Inversamente, setores cujas
receitas são sensíveis a inflação ou câmbio podem responder ao choque sem responder à surpresa.

**Implementação.** Os Passos 1, 2 e 4, o teste de igualdade e o teste conjunto são reestimados com
$X_t = \varepsilon_t$ no lugar de $S_t$, em cada especificação, e comparados com a surpresa **na mesma
amostra de meses** (a especificação principal passa a começar em junho de 2003). Como as unidades diferem,
os desvios $d_i$ são também expressos por um desvio-padrão do regressor. O choque é tratado como dado: o
bootstrap não reestima o VAR, de modo que a incerteza de estimação do próprio choque (regressor gerado;
Pagan, 1984) não está incorporada. Os intervalos tendem, por isso, a ser estreitos demais: a ausência
de significância é reforçada, e coeficientes significativos pedem cautela. Implementação:
`etapas/e08_choque.py`.

## 6. Reprodutibilidade

Todas as escolhas (amostras, variantes de robustez, nível de confiança, parâmetros do bootstrap) estão
em `config.yaml`. Os dados brutos são mantidos como baixados, com hash SHA-256 registrado em
`data/raw/SHA256SUMS.txt` e origem em `data/raw/FONTES.md`. Cada execução de etapa grava em
`resultados/logs/` o commit, o hash das entradas e saídas, um resumo numérico e as versões dos pacotes.

## Referências

BERNANKE, B. S.; KUTTNER, K. N. What explains the stock market's reaction to Federal Reserve policy?
*The Journal of Finance*, v. 60, n. 3, p. 1221-1257, 2005.

GERTLER, M.; KARADI, P. Monetary policy surprises, credit costs, and economic activity. *American
Economic Journal: Macroeconomics*, v. 7, n. 1, p. 44-76, 2015.

GOMES, D. B. P.; IACHAN, F. S.; RUHE, A. P.; SANTOS, C. Monetary policy and labor markets in a
developing economy. Working paper, dez. 2025.

GÜRKAYNAK, R. S.; SACK, B.; SWANSON, E. T. Do actions speak louder than words? The response of asset
prices to monetary policy actions and statements. *International Journal of Central Banking*, v. 1,
n. 1, p. 55-93, 2005.

HOLM, S. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of
Statistics*, v. 6, n. 2, p. 65-70, 1979.

JAROCIŃSKI, M.; KARADI, P. Deconstructing monetary policy surprises: the role of information shocks.
*American Economic Journal: Macroeconomics*, v. 12, n. 2, p. 1-43, 2020.

KÜNSCH, H. R. The jackknife and the bootstrap for general stationary observations. *The Annals of
Statistics*, v. 17, n. 3, p. 1217-1241, 1989.

KUTTNER, K. N. Monetary policy surprises and interest rates: evidence from the Fed funds futures
market. *Journal of Monetary Economics*, v. 47, n. 3, p. 523-544, 2001.

MERTENS, K.; RAVN, M. O. The dynamic effects of personal and corporate income tax changes in the
United States. *American Economic Review*, v. 103, n. 4, p. 1212-1247, 2013.

NAKAMURA, E.; STEINSSON, J. High-frequency identification of monetary non-neutrality: the information
effect. *The Quarterly Journal of Economics*, v. 133, n. 3, p. 1283-1330, 2018.

NEWEY, W. K.; WEST, K. D. A simple, positive semi-definite, heteroskedasticity and autocorrelation
consistent covariance matrix. *Econometrica*, v. 55, n. 3, p. 703-708, 1987.

PAGAN, A. Econometric issues in the analysis of regressions with generated regressors. *International
Economic Review*, v. 25, n. 1, p. 221-247, 1984.

STOCK, J. H.; WATSON, M. W. Identification and estimation of dynamic causal effects in macroeconomics
using external instruments. *The Economic Journal*, v. 128, n. 610, p. 917-948, 2018.
