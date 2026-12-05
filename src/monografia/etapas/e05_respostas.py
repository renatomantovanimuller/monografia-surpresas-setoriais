"""Etapa 5 — Passos 1 e 2: resposta do mercado e dos setores à surpresa monetária.

    Passo 1:  Rₘ,ₜ = aₘ + γₘ Sₜ + uₜ           Passo 2:  Rᵢ,ₜ = aᵢ + γᵢ Sₜ + uᵢ,ₜ

Especificação principal: retornos brutos (%). Verificação: retornos excedentes.
γ = variação do retorno mensal (p.p.) por 1 p.p. de surpresa; efeitos para 10 pb e 1 desvio-padrão.
Teste de igualdade H0: γ₁ = … = γ₇ com os setores empilhados e erros agrupados por mês.
"""
from __future__ import annotations

import pandas as pd
import statsmodels.formula.api as smf

from .. import dados
from ..config import ESPECIFICACOES, SETORES, recortar, rotulo_especificacao
from ..estatistica import mqo_nw
from ..saidas import CINZA, COR, MARCADOR, legenda_abaixo, TEXTO, plt, salvar_figura, salvar_tabela

NOME = "respostas"
TITULO = "Passos 1 e 2 — Resposta do mercado e dos setores à surpresa; teste de igualdade"


def entradas() -> list:
    return [dados.BASE]


def teste_igualdade(b: pd.DataFrame, sufixo: str = "", regressor: str = "surpresa") -> dict:
    longo = b[[s + sufixo for s in SETORES]].copy()
    longo.columns = SETORES
    longo = longo.stack().rename("r").reset_index()
    longo.columns = ["mes", "setor", "r"]
    longo["S"] = b[regressor].reindex(longo["mes"]).values
    longo = longo.dropna(subset=["r"]).reset_index(drop=True)
    grupos = pd.factorize(longo["mes"].astype(str))[0]
    m = smf.ols("r ~ 0 + C(setor) + C(setor):S", data=longo).fit(cov_type="cluster", cov_kwds={"groups": grupos})
    nomes = [n for n in m.params.index if n.endswith(":S")]
    w = m.wald_test(", ".join(f"{nomes[0]} = {n}" for n in nomes[1:]), scalar=True)
    return {"Wald": float(w.statistic), "gl": len(nomes) - 1, "p-valor": float(w.pvalue), "Observações": int(m.nobs)}


def executar() -> tuple[list, dict]:
    base = dados.carregar()
    linhas, igual = [], []
    for e in ESPECIFICACOES:
        b = recortar(base, e)
        dp = b["surpresa"].std()
        for retorno, suf in [("bruto", ""), ("excedente", "_exc")]:
            for serie in ["Mercado"] + SETORES:
                r = mqo_nw(b[serie + suf], b["surpresa"])
                linhas.append({"Especificação": rotulo_especificacao(e), "esp": e, "Retorno": retorno, "Série": serie,
                               "γ": r["coef"], "EP (NW)": r["ep_nw"], "IC inf.": r["ic_inf"], "IC sup.": r["ic_sup"],
                               "p-valor": r["p_valor"], "EP (HC3)": r["ep_hc3"], "R²": r["r2"], "Meses": r["n_meses"],
                               "Efeito de 10 pb": 0.1 * r["coef"], "Efeito de 1 dp": dp * r["coef"]})
            igual.append({"Especificação": rotulo_especificacao(e), "Retorno": retorno,
                          **teste_igualdade(b, suf)})
    t = pd.DataFrame(linhas)
    principal = t[t["Retorno"] == "bruto"].drop(columns=["esp", "Retorno"])
    saidas = salvar_tabela(principal, "t05_respostas", "Tabela 5 — Resposta do mercado e dos setores à surpresa (Passos 1 e 2)",
                           "Retornos brutos mensais (%) sobre a surpresa (p.p.). Erros-padrão Newey-West; IC de 95%. "
                           "Efeitos de 10 pb = 0,1·γ; de 1 dp = γ × desvio-padrão da surpresa na especificação.")
    saidas += salvar_tabela(t.drop(columns="esp"), "t05b_respostas_bruto_e_excedente",
                            "Tabela 5b — Verificação: retornos brutos e excedentes")
    ti = pd.DataFrame(igual)
    saidas += salvar_tabela(ti, "t06_teste_igualdade", "Tabela 6 — Teste de igualdade das respostas setoriais",
                            "H0: γ₁ = … = γ₇. Setores empilhados, um intercepto e um γ por setor, erros agrupados por mês.",
                            casas={"Wald": 2, "p-valor": 4})

    fig, ax = plt.subplots(figsize=(7, 4.6))
    ordem = ["Mercado"] + SETORES
    for desloc, e in zip([-0.17, 0.17], ESPECIFICACOES):
        te = principal[principal["Especificação"] == rotulo_especificacao(e)].set_index("Série").loc[ordem]
        ys = [len(ordem) - 1 - k + desloc for k in range(len(ordem))]
        for yv, (_, r) in zip(ys, te.iterrows()):
            ax.plot([r["IC inf."], r["IC sup."]], [yv, yv], color=COR[e], linewidth=2)
        ax.scatter(te["γ"], ys, color=COR[e], marker=MARCADOR[e], s=36, zorder=3, edgecolor="white",
                   linewidth=0.8, label=rotulo_especificacao(e))
    ax.axvline(0, color=CINZA, linewidth=0.8)
    ax.set_yticks(range(len(ordem)), ordem[::-1])
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Resposta do retorno mensal (p.p.) a 1 p.p. de surpresa (IC 95%)")
    ax.set_title("Figura 5 — Resposta do mercado e dos setores à surpresa", loc="left")
    legenda_abaixo(fig, ax, ncol=2)
    saidas.append(salvar_figura(fig, "f05_respostas"))

    for _, r in principal[principal["Série"] == "Mercado"].iterrows():
        print(f"  {r['Especificação']}: γₘ = {r['γ']:.2f} (EP {r['EP (NW)']:.2f}, p = {r['p-valor']:.3f})")
    for _, r in ti[ti["Retorno"] == "bruto"].iterrows():
        print(f"  Igualdade entre setores, {r['Especificação']}: Wald = {r['Wald']:.1f}, p = {r['p-valor']:.4f}")
    return saidas, {"mercado": principal[principal["Série"] == "Mercado"][["Especificação", "γ", "EP (NW)", "p-valor"]].to_dict("records"),
                    "igualdade": ti.to_dict("records")}
