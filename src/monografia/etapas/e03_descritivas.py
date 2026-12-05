"""Etapa 3 — Base mensal e análise descritiva das surpresas

Saídas por especificação: estatísticas da surpresa, dos retornos e do número de ações por carteira;
maiores surpresas; figuras da série, do histograma e da dispersão surpresa × mercado.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .. import dados
from ..config import DADOS_PROCESSADOS, ESPECIFICACOES, SETORES, periodo, recortar, rotulo_especificacao
from ..saidas import CINZA, COR, MARCADOR, legenda_abaixo, plt, salvar_figura, salvar_tabela

NOME = "descritivas"
TITULO = "Base mensal, estatísticas descritivas e figuras da surpresa"


def entradas() -> list:
    return [DADOS_PROCESSADOS / "retornos_mensais.csv", DADOS_PROCESSADOS / "surpresa_mensal.csv",
            DADOS_PROCESSADOS / "surpresa_eventos.csv", DADOS_PROCESSADOS / "n_acoes_mensal.csv"]


def estatisticas_surpresa(s: pd.Series, n_eventos: pd.Series) -> dict:
    com = s[n_eventos > 0]
    return {
        "Meses": len(s), "Meses com reunião": int((n_eventos > 0).sum()),
        "Proporção de meses com S = 0": (s == 0).mean(),
        "Média (p.p.)": s.mean(), "Desvio-padrão (p.p.)": s.std(),
        "Desvio-padrão, meses com reunião (p.p.)": com.std(),
        "Mínimo": s.min(), "Percentil 5": s.quantile(0.05), "Percentil 25": s.quantile(0.25),
        "Mediana": s.median(), "Percentil 75": s.quantile(0.75), "Percentil 95": s.quantile(0.95),
        "Máximo": s.max(), "Amplitude": s.max() - s.min(),
        "Proporção |S| ≥ 10 pb (meses com reunião)": (com.abs() >= 0.10).mean(),
    }


def executar() -> tuple[list, dict]:
    base = dados.montar()
    base.to_csv(dados.BASE, float_format="%.8f")
    saidas = [dados.BASE]
    esp = list(ESPECIFICACOES)

    # Tabela 1: surpresa por especificação
    t1 = pd.DataFrame({rotulo_especificacao(e): estatisticas_surpresa(recortar(base, e)["surpresa"],
                                                                     recortar(base, e)["n_eventos"]) for e in esp})
    t1.index.name = "Estatística"
    saidas += salvar_tabela(t1, "t01_descritivas_surpresa", "Tabela 1 — Estatísticas descritivas da surpresa monetária mensal",
                            "Surpresa em pontos percentuais; S > 0 indica aperto não antecipado. Meses sem reunião recebem S = 0.",
                            indice=True)

    # Tabela 2: maiores surpresas (amostra completa)
    ev = pd.read_csv(DADOS_PROCESSADOS / "surpresa_eventos.csv", parse_dates=["date", "meeting_date"])
    ev["mes"] = ev["date"].dt.to_period("M")
    reunioes = ev.groupby("mes")["meeting_date"].apply(lambda d: ", ".join(d.dt.strftime("%d/%m/%Y")))
    s = recortar(base, "principal")["surpresa"]
    top = pd.concat([s.nlargest(5).to_frame().assign(Tipo="Contracionista"),
                     s.nsmallest(5).to_frame().assign(Tipo="Expansionista")])
    top["Reunião do Copom"] = reunioes.reindex(top.index).values
    top["Retorno do mercado no mês (%)"] = base.loc[top.index, "Mercado"].values
    top = top.rename(columns={"surpresa": "Surpresa (p.p.)"})
    top.index = top.index.astype(str)
    top.index.name = "Mês"
    saidas += salvar_tabela(top[["Tipo", "Reunião do Copom", "Surpresa (p.p.)", "Retorno do mercado no mês (%)"]],
                            "t02_maiores_surpresas", "Tabela 2 — Maiores surpresas mensais (2003–2023)", indice=True)

    # Tabela 3: retornos mensais e número de ações, por especificação
    n = pd.read_csv(DADOS_PROCESSADOS / "n_acoes_mensal.csv", index_col="mes")
    n.index = pd.PeriodIndex(n.index, freq="M")
    linhas = []
    for e in esp:
        b, ne = recortar(base, e), n.loc[periodo(ESPECIFICACOES[e]["inicio"]):periodo(ESPECIFICACOES[e]["fim"])]
        for col in SETORES + ["Mercado", "Risk_Free"]:
            r = b[col].dropna()
            linhas.append({"Especificação": rotulo_especificacao(e),
                           "Série": {"Risk_Free": "Taxa livre de risco"}.get(col, col),
                           "Meses": len(r), "Média (%)": r.mean(), "Desvio-padrão (%)": r.std(),
                           "Mínimo (%)": r.min(), "Máximo (%)": r.max(),
                           "Mín. de ações na carteira": float(ne[col].min()) if col in SETORES else np.nan,
                           "Meses com < 5 ações": float((ne[col] < 5).sum()) if col in SETORES else np.nan})
    t3 = pd.DataFrame(linhas)
    saidas += salvar_tabela(t3, "t03_descritivas_retornos", "Tabela 3 — Retornos mensais e composição das carteiras",
                            "Carteiras setoriais do NEFIN ponderadas por valor. Construção não tem ações antes de fev./2007.",
                            casas={"Mín. de ações na carteira": 0, "Meses com < 5 ações": 0})

    # Figura 1: série no tempo
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    ax.bar(s.index.to_timestamp(), s.values, width=25, color=COR["principal"])
    ax.axhline(0, color=CINZA, linewidth=0.8)
    inicio_comum = periodo(ESPECIFICACOES["comum"]["inicio"]).to_timestamp()
    ax.axvline(inicio_comum, color=COR["comum"], linestyle="--", linewidth=1.2)
    ax.annotate("início da amostra comum", (inicio_comum, s.max()), xytext=(5, 0), textcoords="offset points",
                fontsize=8, color=CINZA, va="top")
    ax.set_ylabel("Surpresa mensal (p.p.)")
    ax.set_title("Figura 1 — Surpresa monetária mensal, 2003–2023", loc="left")
    saidas.append(salvar_figura(fig, "f01_surpresa_tempo"))

    # Figura 2: histograma dos meses com reunião
    com = s[base.loc[s.index, "n_eventos"] > 0]
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.hist(com, bins=30, color=COR["principal"], edgecolor="white", linewidth=1)
    ax.set_xlabel("Surpresa mensal (p.p.), meses com reunião")
    ax.set_ylabel("Número de meses")
    ax.set_title(f"Figura 2 — Distribuição da surpresa (n = {len(com)})", loc="left")
    saidas.append(salvar_figura(fig, "f02_histograma"))

    # Figura 3: dispersão surpresa × mercado, com a reta de MQO de cada especificação
    fig, ax = plt.subplots(figsize=(5.5, 4.2))
    ax.scatter(base["surpresa"], base["Mercado"], s=16, color="#9bb9dc", edgecolor="white", linewidth=0.4,
               label="Meses (2003–2023)")
    for e in esp:
        b = recortar(base, e)
        inc, cte = np.polyfit(b["surpresa"], b["Mercado"], 1)
        xs = np.linspace(base["surpresa"].min(), base["surpresa"].max(), 50)
        ax.plot(xs, cte + inc * xs, color=COR[e], linestyle="-" if e == "principal" else "--",
                label=f"MQO, {rotulo_especificacao(e)}: {inc:+.2f}".replace(".", ",").replace("-", "−"))
    ax.axhline(0, color=CINZA, linewidth=0.6)
    ax.axvline(0, color=CINZA, linewidth=0.6)
    ax.set_xlabel("Surpresa mensal (p.p.)")
    ax.set_ylabel("Retorno mensal do mercado (%)")
    ax.set_title("Figura 3 — Surpresa e retorno do mercado", loc="left")
    legenda_abaixo(fig, ax, ncol=1)
    fig.subplots_adjust(bottom=0.28)
    saidas.append(salvar_figura(fig, "f03_dispersao_mercado"))

    dp = {e: recortar(base, e)["surpresa"].std() for e in esp}
    print(f"  Base: {len(base)} meses | 1 dp da surpresa: " + ", ".join(f"{e} = {v:.4f} p.p." for e, v in dp.items()))
    return saidas, {"meses_base": len(base), "desvio_padrao_surpresa": dp}
