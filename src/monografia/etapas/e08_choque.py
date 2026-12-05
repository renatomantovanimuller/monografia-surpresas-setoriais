"""Etapa 8 — Medida alternativa: choque monetário estrutural de Gomes, Iachan, Ruhe e Santos (2025).

O choque é recuperado pelos autores num proxy-SVAR mensal (Selic, IPCA, IBC-Br, desemprego, câmbio
e crédito/PIB), com a surpresa de alta frequência como instrumento externo:

    εₜ = s′Σ⁻¹uₜ / (s′Σ⁻¹s),

isto é, uma combinação linear das inovações de forma reduzida de todas as variáveis do VAR no mês,
condicionais a cinco defasagens. Unidade: choque que eleva a Selic em 0,25 p.p. no impacto.

Reestima os Passos 1, 2 e 4 e o teste de igualdade com X = choque, em cada especificação, e
compara com a surpresa NA MESMA AMOSTRA DE MESES (o choque começa em 2003-06). Como as unidades
diferem, os efeitos são comparados também por um desvio-padrão do regressor.
"""
from __future__ import annotations

import pandas as pd

from .. import dados
from ..comparacao import comparar
from ..config import CFG, ESPECIFICACOES, SETORES, recortar, rotulo_especificacao  # noqa: F401
from ..estatistica import mqo_nw
from ..config import TABELAS
from ..saidas import CINZA, COR, MARCADOR, legenda_abaixo, plt, salvar_figura, salvar_tabela
from .e05_respostas import teste_igualdade

NOME = "choque"
TITULO = "Robustez — choque monetário estrutural (proxy-SVAR) × surpresa de alta frequência"

CHOQUE = CFG["robustez"]["choque_estrutural"]["coluna"]
MEDIDAS = {"surpresa": "Surpresa", CHOQUE: "Choque estrutural"}
ESTILO = {"surpresa": "principal", CHOQUE: "terceira"}       # cores/marcadores da paleta validada


ROBUSTEZ_AMOSTRAL = TABELAS / "t10_robustez_setores.csv"
DESTAQUE = ["Financeiro", "Indústria", "Energia"]


def entradas() -> list:
    return [dados.BASE, ROBUSTEZ_AMOSTRAL]


def amostra(base: pd.DataFrame, e: str) -> pd.DataFrame:
    """Especificação `e` restrita aos meses em que o choque está disponível."""
    return recortar(base, e).dropna(subset=[CHOQUE])


def rotulo(b: pd.DataFrame, e: str) -> str:
    """Rótulo com o período efetivamente usado (a principal começa em 06/2003 com o choque)."""
    nome = rotulo_especificacao(e).split(" (")[0]
    return f"{nome} ({b.index.min().strftime('%m/%Y')}–{b.index.max().strftime('%m/%Y')})"


def propriedades(b: pd.DataFrame, rot: str) -> list[dict]:
    corr = b[["surpresa", CHOQUE]].corr().iloc[0, 1]
    return [{"Especificação": rot, "Medida": nome, "Meses": len(b), "Média": b[c].mean(), "Desvio-padrão": b[c].std(),
             "Mínimo": b[c].min(), "Máximo": b[c].max(), "Autocorrelação (1)": b[c].autocorr(1),
             "% de meses = 0": 100 * (b[c] == 0).mean(), "Corr. surpresa × choque": corr}
            for c, nome in MEDIDAS.items()]


def figura_series(base: pd.DataFrame) -> plt.Figure:
    b = amostra(base, "principal")
    t = b.index.to_timestamp()
    fig, eixos = plt.subplots(2, 1, figsize=(10, 5.2), sharex=True, sharey=True)
    for ax, (c, nome) in zip(eixos, MEDIDAS.items()):
        z = (b[c] - b[c].mean()) / b[c].std()
        ax.vlines(t, 0, z, color=COR[ESTILO[c]], linewidth=1.6)
        ax.axhline(0, color=CINZA, linewidth=0.6)
        ax.set_ylabel("Desvios-padrão")
        ax.set_title(nome + (" — zero nos meses sem reunião do Copom" if c == "surpresa"
                             else " — definido em todos os meses"), loc="left", fontsize=9.5)
    fig.suptitle("Figura 8 — Surpresa de alta frequência e choque estrutural, padronizados", x=0.02, ha="left",
                 fontsize=11)
    return fig


def figura_diferencas(comp: pd.DataFrame) -> plt.Figure:
    fig, eixos = plt.subplots(1, len(ESPECIFICACOES), figsize=(10, 4.6), sharex=True, sharey=True)
    for ax, e in zip(eixos, ESPECIFICACOES):
        ce = comp[comp["esp"] == e]
        for k, (c, nome) in enumerate(MEDIDAS.items()):
            cv = ce[ce["medida"] == c].set_index("setor").loc[SETORES[::-1]]
            ys = [i + (0.17 if k == 0 else -0.17) for i in range(len(SETORES))]
            for yv, (_, r) in zip(ys, cv.iterrows()):
                ax.plot([r["dif_dp_ic_inf"], r["dif_dp_ic_sup"]], [yv, yv], color=COR[ESTILO[c]], linewidth=1.8)
            ax.scatter(cv["dif_dp"], ys, color=COR[ESTILO[c]], marker=MARCADOR[ESTILO[c]], s=28, zorder=3,
                       edgecolor="white", linewidth=0.6, label=nome)
        ax.axvline(0, color=CINZA, linewidth=0.8)
        ax.set_yticks(range(len(SETORES)), SETORES[::-1])
        ax.grid(axis="y", visible=False)
        ax.set_title(ce["Especificação"].iloc[0], loc="left")
        ax.set_xlabel("γᵢ − βᵢγₘ por 1 dp do regressor (p.p.), IC 95%")
    legenda_abaixo(fig, eixos[0], ncol=2)
    fig.suptitle("Figura 9 — Desvio em relação ao beta: surpresa × choque estrutural", x=0.02, ha="left", fontsize=11)
    return fig


def estabilidade(comp: pd.DataFrame) -> pd.DataFrame:
    """Reúne, para os setores em destaque, o desvio por 1 dp e o p de Holm em todas as variantes."""
    base = dados.carregar()
    rob = pd.read_csv(ROBUSTEZ_AMOSTRAL)
    linhas = []
    for e in ESPECIFICACOES:
        rot_esp = rotulo_especificacao(e)
        b = recortar(base, e)
        for _, r in rob[(rob["Especificação"] == rot_esp) & rob["Setor"].isin(DESTAQUE)].iterrows():
            v = r["Variante"]
            bv = b if v == "Base" else (b[b["n_eventos"] > 0] if v.startswith("Só") else
                                        b.drop(b["surpresa"].abs().nlargest(CFG["robustez"]["excluir_maiores_surpresas"]).index))
            linhas.append({"Especificação": rot_esp.split(" (")[0], "Variante": f"Surpresa — {v[0].lower() + v[1:]}",
                           "Setor": r["Setor"], "Diferença (1 dp)": r["Diferença"] * bv["surpresa"].std(),
                           "p (Holm)": r["p (Holm)"]})
        for _, r in comp[(comp["esp"] == e) & comp["setor"].isin(DESTAQUE) & (comp["medida"] == CHOQUE)].iterrows():
            linhas.append({"Especificação": rot_esp.split(" (")[0], "Variante": "Choque estrutural",
                           "Setor": r["setor"], "Diferença (1 dp)": r["dif_dp"], "p (Holm)": r["dif_p_holm"]})
    t = pd.DataFrame(linhas)
    t["Setor"] = pd.Categorical(t["Setor"], DESTAQUE)
    t["Especificação"] = pd.Categorical(t["Especificação"], ["Principal", "Amostra comum"])
    return t.sort_values(["Setor", "Especificação"], kind="stable").reset_index(drop=True)


def executar() -> tuple[list, dict]:
    base = dados.carregar()
    props, resp, tabs, conjs = [], [], [], []
    for e in ESPECIFICACOES:
        b = amostra(base, e)
        rot = rotulo(b, e)
        props += propriedades(b, rot)
        for c, nome in MEDIDAS.items():
            dp = b[c].std()
            for serie in ["Mercado"] + SETORES:
                r = mqo_nw(b[serie], b[c])
                resp.append({"Especificação": rot, "Série": serie, "Medida": nome, "γ": r["coef"], "EP (NW)": r["ep_nw"],
                             "p-valor": r["p_valor"], "Efeito de 1 dp": dp * r["coef"],
                             "IC inf. (1 dp)": dp * r["ic_inf"], "IC sup. (1 dp)": dp * r["ic_sup"],
                             "Meses": r["n_meses"]})
            t, cj = comparar(b, nome, regressor=c)
            for orig, novo in [("diferenca", "dif_dp"), ("dif_ic_inf", "dif_dp_ic_inf"), ("dif_ic_sup", "dif_dp_ic_sup")]:
                t[novo] = dp * t[orig]
            t.insert(0, "Especificação", rot)
            t["medida"] = c
            t["esp"] = e
            ig = teste_igualdade(b, regressor=c)
            tabs.append(t)
            conjs.append({"Especificação": rot, **cj, "igualdade_wald": ig["Wald"], "igualdade_gl": ig["gl"],
                          "igualdade_p": ig["p-valor"]})
            print(f"  {rot} | {nome}: γₘ = {cj['gamma_m']:.2f} (p = {cj['gamma_m_p']:.3f}); "
                  f"igualdade p = {ig['p-valor']:.4f}; Wald dif. = 0 p = {cj['p_wald']:.4f}")
    comp, conj = pd.concat(tabs, ignore_index=True), pd.DataFrame(conjs)

    nota_amostra = ("Mesma amostra de meses para as duas medidas: a especificação principal começa em 06/2003, "
                    "primeiro mês do choque estrutural. Unidades: surpresa em p.p.; choque = choque que eleva a "
                    "Selic em 0,25 p.p. no impacto.")
    saidas = salvar_tabela(pd.DataFrame(props), "t12_choque_propriedades",
                           "Tabela 12 — Propriedades da surpresa e do choque estrutural", nota_amostra,
                           casas={"% de meses = 0": 1})
    saidas += salvar_tabela(pd.DataFrame(resp), "t13_choque_respostas",
                            "Tabela 13 — Respostas do mercado e dos setores: surpresa × choque estrutural",
                            "Retornos brutos mensais (%). Erros-padrão Newey-West. Efeito de 1 dp = γ × desvio-padrão "
                            "do regressor na amostra. " + nota_amostra, casas={"p-valor": 4})

    tab = comp.rename(columns={"variante": "Medida", "setor": "Setor", "n_meses": "Meses", "gamma_obs": "γᵢ",
                               "beta": "βᵢ", "implicita": "βᵢγₘ", "diferenca": "Diferença", "dif_dp": "Diferença (1 dp)",
                               "dif_dp_ic_inf": "IC inf. (1 dp)", "dif_dp_ic_sup": "IC sup. (1 dp)",
                               "dif_p_boot": "p (bootstrap)", "dif_p_holm": "p (Holm)"})
    saidas += salvar_tabela(tab[["Especificação", "Medida", "Setor", "Meses", "γᵢ", "βᵢ", "βᵢγₘ", "Diferença",
                                 "Diferença (1 dp)", "IC inf. (1 dp)", "IC sup. (1 dp)", "p (bootstrap)", "p (Holm)"]],
                            "t14_choque_comparacao_beta",
                            "Tabela 14 — Desvio em relação ao beta (Passo 4): surpresa × choque estrutural",
                            "Diferença = γᵢ − βᵢγₘ, nas unidades do regressor e por 1 dp. IC e p-valores por bootstrap "
                            "em blocos móveis de 6 meses (9.999 réplicas); Holm para os 7 testes de cada medida.",
                            casas={"p (bootstrap)": 4, "p (Holm)": 4})
    tc = conj.rename(columns={"variante": "Medida", "n_meses": "Meses", "gamma_m": "γₘ", "gamma_m_ep_nw": "EP γₘ (NW)",
                              "gamma_m_p": "p γₘ", "igualdade_wald": "Wald (igualdade)", "igualdade_p": "p (igualdade)",
                              "wald_diferencas_zero": "Wald (dif. = 0)", "p_wald": "p (dif. = 0)"})
    saidas += salvar_tabela(tc[["Especificação", "Medida", "Meses", "γₘ", "EP γₘ (NW)", "p γₘ", "Wald (igualdade)",
                                "p (igualdade)", "Wald (dif. = 0)", "p (dif. = 0)"]], "t15_choque_testes_conjuntos",
                            "Tabela 15 — Mercado agregado e testes conjuntos: surpresa × choque estrutural",
                            "Igualdade: H0 γ₁ = … = γ₇ (setores empilhados, erros agrupados por mês, 6 gl). "
                            "Dif. = 0: H0 todos os γᵢ − βᵢγₘ = 0 (covariância bootstrap, 7 gl).",
                            casas={"p γₘ": 4, "p (igualdade)": 4, "p (dif. = 0)": 4})
    saidas += salvar_tabela(estabilidade(comp), "t16_estabilidade_desvios",
                            "Tabela 16 — Estabilidade dos desvios em relação ao beta: Financeiro, Indústria e Energia",
                            "Desvio dᵢ = γᵢ − βᵢγₘ por 1 dp do regressor da variante; p de Holm sobre os 7 setores. "
                            "Financeiro e Indústria só se afastam do beta com a surpresa e na especificação principal; "
                            "com o choque estrutural, que incorpora as inovações de inflação, atividade, câmbio e "
                            "crédito do mês, os dois desvios desaparecem, e Energia passa a se destacar.",
                            casas={"p (Holm)": 4})
    saidas.append(salvar_figura(figura_series(base), "f08_surpresa_choque"))
    saidas.append(salvar_figura(figura_diferencas(comp), "f09_choque_diferencas"))

    foco = comp[comp["setor"].isin(["Financeiro", "Indústria"])][["Especificação", "variante", "setor", "dif_dp",
                                                                   "dif_p_holm"]]
    return saidas, {"testes": conj.to_dict("records"), "financeiro_industria": foco.to_dict("records")}
