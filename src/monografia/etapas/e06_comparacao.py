"""Etapa 6 — Passo 4: resposta observada × resposta implícita pelo beta.

Diferenças com IC por bootstrap em blocos, Holm e teste conjunto (ver `comparacao.py`).
Verificação alternativa: Rᵢ − Rf = a + b (Rₘ − Rf) + δᵢ S (resposta além do mercado).
"""
from __future__ import annotations

import pandas as pd
import statsmodels.api as sm

from .. import dados
from ..comparacao import comparar
from ..config import ESPECIFICACOES, SETORES, recortar, rotulo_especificacao
from ..estatistica import holm, nw_lags
from ..saidas import CINZA, COR, MARCADOR, TEXTO, plt, salvar_figura, salvar_tabela

NOME = "comparacao"
TITULO = "Passo 4 — Resposta observada × implícita pelo beta (bootstrap) e figura de 45°"


def entradas() -> list:
    return [dados.BASE]


def delta_condicional(b: pd.DataFrame, rotulo: str) -> pd.DataFrame:
    linhas = []
    for s in SETORES:
        d = b[[s + "_exc", "Mercado_exc", "surpresa"]].dropna()
        r = sm.OLS(d[s + "_exc"], sm.add_constant(d[["Mercado_exc", "surpresa"]])).fit(
            cov_type="HAC", cov_kwds={"maxlags": nw_lags(len(d))})
        linhas.append({"Especificação": rotulo, "Setor": s, "β condicional": r.params["Mercado_exc"],
                       "δ": r.params["surpresa"], "EP (NW)": r.bse["surpresa"], "p-valor": r.pvalues["surpresa"],
                       "Meses": len(d)})
    out = pd.DataFrame(linhas)
    out["p-valor (Holm)"] = holm(out.set_index("Setor")["p-valor"]).values
    return out


def figura_45(comp: pd.DataFrame) -> plt.Figure:
    fig, eixos = plt.subplots(1, len(ESPECIFICACOES), figsize=(10, 5.2), sharey=True)
    # limites pelos pontos estimados; intervalos mais largos ficam truncados na borda do gráfico
    pts = pd.concat([comp["gamma_obs"], comp["implicita"]])
    lo, hi = pts.min() - 6, pts.max() + 6
    for ax, e in zip(eixos, ESPECIFICACOES):
        c = comp[comp["variante"] == rotulo_especificacao(e)].sort_values("gamma_obs")
        ax.plot([lo, hi], [lo, hi], color=CINZA, linestyle="--", linewidth=1.1, label="45°: γᵢ = βᵢγₘ")
        for _, r in c.iterrows():
            ax.plot([r["implicita"]] * 2, [r["gamma_ic_inf"], r["gamma_ic_sup"]], color=COR[e], alpha=0.35, linewidth=2)
        ax.scatter(c["implicita"], c["gamma_obs"], color=COR[e], marker=MARCADOR[e], s=40, zorder=3,
                   edgecolor="white", linewidth=0.8)
        # rótulos ao lado de cada ponto, afastados verticalmente só o necessário para não se sobreporem
        folga = (hi - lo) * 0.045
        ys_rot, ultimo = [], -float("inf")
        for y in c["gamma_obs"]:
            ultimo = max(y, ultimo + folga)
            ys_rot.append(ultimo)
        excesso = (ys_rot[-1] - c["gamma_obs"].iloc[-1]) / 2
        for (_, r), yr in zip(c.iterrows(), ys_rot):
            ax.annotate(r["setor"], (r["implicita"], r["gamma_obs"]), xytext=(r["implicita"] + (hi - lo) * 0.06,
                        yr - excesso), fontsize=8, color=TEXTO, va="center",
                        arrowprops={"arrowstyle": "-", "color": "#b5b5b5", "linewidth": 0.6, "shrinkA": 0, "shrinkB": 3})
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        ax.set_aspect("equal")
        ax.axhline(0, color=CINZA, linewidth=0.5)
        ax.axvline(0, color=CINZA, linewidth=0.5)
        ax.set_title(rotulo_especificacao(e), loc="left")
        ax.set_xlabel("Resposta implícita pelo beta, β̂ᵢγ̂ₘ (p.p.)")
    eixos[0].set_ylabel("Resposta estimada, γ̂ᵢ (p.p.), IC 95%")
    eixos[0].legend(loc="upper left", fontsize=8)
    fig.suptitle("Figura 6 — Resposta observada × resposta implícita pelo beta (IC truncados na borda)", x=0.02,
                 ha="left", fontsize=11)
    return fig


def executar() -> tuple[list, dict]:
    base = dados.carregar()
    tabs, conjs, deltas = [], [], []
    for e in ESPECIFICACOES:
        b, rot = recortar(base, e), rotulo_especificacao(e)
        t, c = comparar(b, rot)
        tabs.append(t)
        conjs.append(c)
        deltas.append(delta_condicional(b, rot))
        print(f"  {rot}: γₘ = {c['gamma_m']:.2f} | H0 todas as diferenças = 0: Wald = {c['wald_diferencas_zero']:.1f}, "
              f"p = {c['p_wald']:.4f}")
    comp, conj, delta = pd.concat(tabs, ignore_index=True), pd.DataFrame(conjs), pd.concat(deltas, ignore_index=True)

    tab = comp.rename(columns={"variante": "Especificação", "setor": "Setor", "n_meses": "Meses",
                               "gamma_obs": "γᵢ observada", "beta": "βᵢ", "implicita": "βᵢγₘ implícita",
                               "diferenca": "Diferença", "dif_ic_inf": "Dif. IC inf.", "dif_ic_sup": "Dif. IC sup.",
                               "dif_p_boot": "p (bootstrap)", "dif_p_holm": "p (Holm)"})
    cols = ["Especificação", "Setor", "Meses", "γᵢ observada", "βᵢ", "βᵢγₘ implícita", "Diferença",
            "Dif. IC inf.", "Dif. IC sup.", "p (bootstrap)", "p (Holm)"]
    saidas = salvar_tabela(tab[cols], "t07_comparacao_beta", "Tabela 7 — Resposta observada × implícita pelo beta (Passo 4)",
                           "Diferença = γᵢ − βᵢγₘ. IC de 95% e p-valores por bootstrap em blocos móveis de 6 meses "
                           "(9.999 réplicas); p de Holm corrige os 7 testes.", casas={"p (bootstrap)": 4, "p (Holm)": 4})
    comp.to_csv(saidas[0].with_name("t07_comparacao_beta_completa.csv"), index=False, float_format="%.6f")
    saidas.append(saidas[0].with_name("t07_comparacao_beta_completa.csv"))

    tc = conj.rename(columns={"variante": "Especificação", "n_meses": "Meses", "gamma_m": "γₘ",
                              "gamma_m_ep_nw": "EP γₘ (NW)", "gamma_m_p": "p γₘ",
                              "wald_diferencas_zero": "Wald (dif. = 0)", "gl": "gl", "p_wald": "p (Wald)",
                              "spearman_obs_vs_implicita": "Spearman", "p_spearman": "p (Spearman)"})
    saidas += salvar_tabela(tc[["Especificação", "Meses", "γₘ", "EP γₘ (NW)", "p γₘ", "Wald (dif. = 0)", "gl",
                                "p (Wald)", "Spearman", "p (Spearman)"]], "t08_testes_conjuntos",
                            "Tabela 8 — Mercado agregado e testes conjuntos",
                            "Wald: H0 todas as diferenças γᵢ − βᵢγₘ = 0, covariância bootstrap, qui-quadrado com 7 gl. "
                            "Spearman entre γᵢ observadas e implícitas (7 pontos, descritivo).",
                            casas={"p γₘ": 4, "p (Wald)": 4, "p (Spearman)": 4})
    saidas += salvar_tabela(delta, "t09_delta_condicional", "Tabela 9 — Verificação: resposta além do mercado (δᵢ)",
                            "Rᵢ − Rf = a + b(Rₘ − Rf) + δᵢS; erros-padrão Newey-West; Holm para os 7 testes.",
                            casas={"p-valor": 4, "p-valor (Holm)": 4})
    saidas.append(salvar_figura(figura_45(comp), "f06_45graus"))
    return saidas, {"testes_conjuntos": conj.to_dict("records")}
