"""Etapa 4 — Passo 3 do roteiro: beta de mercado fixo por setor (seções 3.1 e 4.5).

    Rᵢ,ₜ − Rf,ₜ = αᵢ + βᵢ (Rₘ,ₜ − Rf,ₜ) + εᵢ,ₜ     (retornos mensais em %)

MQO com erros-padrão Newey-West; HC3 como verificação. Uma estimação por especificação.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import dados
from ..config import ESPECIFICACOES, SETORES, recortar, rotulo_especificacao
from ..estatistica import Z, mqo_nw
from ..saidas import CINZA, COR, MARCADOR, legenda_abaixo, plt, salvar_figura, salvar_tabela

NOME = "betas"
TITULO = "Passo 3 — Betas de mercado dos setores"


def entradas() -> list:
    return [dados.BASE]


def executar() -> tuple[list, dict]:
    base = dados.carregar()
    linhas = []
    for e in ESPECIFICACOES:
        b = recortar(base, e)
        for s in SETORES:
            r = mqo_nw(b[s + "_exc"], b["Mercado_exc"])
            linhas.append({"Especificação": rotulo_especificacao(e), "esp": e, "Setor": s, "Beta": r["coef"],
                           "EP (NW)": r["ep_nw"], "IC inf.": r["ic_inf"], "IC sup.": r["ic_sup"],
                           "t (β = 1)": (r["coef"] - 1) / r["ep_nw"], "EP (HC3)": r["ep_hc3"],
                           "Alfa mensal (%)": r["alfa"], "R²": r["r2"], "Meses": r["n_meses"],
                           "Início": r["inicio"], "Fim": r["fim"]})
    t = pd.DataFrame(linhas)
    saidas = salvar_tabela(t.drop(columns="esp"), "t04_betas", "Tabela 4 — Betas de mercado por setor (Passo 3)",
                           "MQO em retornos excedentes mensais; erros-padrão Newey-West; IC de 95%.")

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ordem = t[t["esp"] == "principal"].sort_values("Beta")["Setor"].tolist()
    y = {s: k for k, s in enumerate(ordem)}
    for desloc, e in zip([-0.15, 0.15], ESPECIFICACOES):
        te = t[t["esp"] == e]
        for _, r in te.iterrows():
            ax.plot([r["IC inf."], r["IC sup."]], [y[r["Setor"]] + desloc] * 2, color=COR[e], linewidth=2)
        ax.scatter(te["Beta"], [y[s] + desloc for s in te["Setor"]], color=COR[e], marker=MARCADOR[e], s=36,
                   zorder=3, edgecolor="white", linewidth=0.8, label=rotulo_especificacao(e))
    ax.axvline(1, color=CINZA, linestyle="--", linewidth=1)
    ax.set_yticks(range(len(ordem)), ordem)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Beta de mercado (IC 95%)")
    ax.set_title("Figura 4 — Betas de mercado por setor", loc="left")
    legenda_abaixo(fig, ax, ncol=2)
    saidas.append(salvar_figura(fig, "f04_betas"))

    resumo = {e: dict(zip(t[t["esp"] == e]["Setor"], t[t["esp"] == e]["Beta"].round(4))) for e in ESPECIFICACOES}
    for e, v in resumo.items():
        print(f"  {rotulo_especificacao(e)}: " + ", ".join(f"{s} {b:.2f}" for s, b in v.items()))
    return saidas, {"betas": resumo}
