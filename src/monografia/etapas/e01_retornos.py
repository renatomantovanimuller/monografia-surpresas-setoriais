"""Etapa 1 — Retornos mensais a partir dos dados diários do NEFIN (roteiro 4.1).

Regras:
  * retorno mensal = prod(1 + r_diário) − 1, só se nenhum dia do mês estiver faltando;
  * mercado bruto diário = (Rm − Rf) + Rf; o excesso mensal é Rm_mensal − Rf_mensal
    (acumular o excesso diário daria outro número);
  * validação: a mesma agregação reproduz o arquivo mensal publicado pelo NEFIN.
"""
from __future__ import annotations

import pandas as pd

from ..config import CFG, DADOS_PROCESSADOS, caminho

NOME = "retornos"
TITULO = "Retornos mensais do NEFIN (diário → mensal) e validação"
SAIDA = DADOS_PROCESSADOS / "retornos_mensais.csv"
SAIDA_N = DADOS_PROCESSADOS / "n_acoes_mensal.csv"
TOLERANCIA = 1e-12


def entradas() -> list:
    return [caminho("nefin_portfolios"), caminho("nefin_fatores_diarios"), caminho("nefin_fatores_mensais")]


def _acumular(agrupado) -> pd.DataFrame:
    composto = agrupado.apply(lambda df: (1 + df).prod(min_count=1) - 1)
    completo = agrupado.apply(lambda df: df.notna().all())
    return composto.where(completo)


def construir() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    setores = CFG["setores"]
    port = pd.read_excel(caminho("nefin_portfolios"), sheet_name=CFG["dados"]["nefin_aba_retornos"])
    port["data"] = pd.to_datetime(port[["year", "month", "day"]])
    port = port.rename(columns=setores).set_index("data")[list(setores.values())]

    fat = pd.read_csv(caminho("nefin_fatores_diarios"), parse_dates=["Date"]).set_index("Date")
    fat["Mercado"] = fat["Rm_minus_Rf"] + fat["Risk_Free"]
    if not port.index.equals(fat.index):
        raise ValueError("Calendários diários das carteiras e dos fatores não coincidem")

    diario = port.join(fat[["Mercado", "Risk_Free"]])
    mensal = _acumular(diario.groupby(diario.index.to_period("M")))
    mensal.index.name = "mes"
    mensal["Mercado_excesso"] = mensal["Mercado"] - mensal["Risk_Free"]

    pub = pd.read_csv(caminho("nefin_fatores_mensais"))
    pub.index = pd.PeriodIndex.from_fields(year=pub["year"], month=pub["month"], freq="M")
    comum = mensal.index.intersection(pub.index)
    validacao = {
        "meses_comparados_com_arquivo_mensal": len(comum),
        "max_dif_rf": float((mensal.loc[comum, "Risk_Free"] - pub.loc[comum, "Risk_Free"]).abs().max()),
        "max_dif_mercado_excesso": float((mensal.loc[comum, "Mercado_excesso"] - pub.loc[comum, "Rm_minus_Rf"]).abs().max()),
    }

    n = pd.read_excel(caminho("nefin_portfolios"), sheet_name=CFG["dados"]["nefin_aba_n_acoes"])
    n.index = pd.PeriodIndex.from_fields(year=n["year"], month=n["month"], freq="M")
    n = n.rename(columns=setores)[list(setores.values())].groupby(level=0).min()
    n.index.name = "mes"
    return mensal, n, validacao


def executar() -> tuple[list, dict]:
    mensal, n, val = construir()
    if max(val["max_dif_rf"], val["max_dif_mercado_excesso"]) > TOLERANCIA:
        raise ValueError(f"Agregação não reproduz o arquivo mensal do NEFIN: {val}")
    mensal.to_csv(SAIDA, float_format="%.12f")
    n.to_csv(SAIDA_N)
    sem_dado = {s: int(mensal[s].isna().sum()) for s in mensal.columns if mensal[s].isna().any()}
    print(f"  Validação contra o arquivo mensal do NEFIN ({val['meses_comparados_com_arquivo_mensal']} meses): "
          f"max|ΔRf| = {val['max_dif_rf']:.1e}, max|Δ(Rm−Rf)| = {val['max_dif_mercado_excesso']:.1e}")
    print(f"  Meses gerados: {mensal.index.min()} a {mensal.index.max()}; meses sem dado por setor: {sem_dado}")
    return [SAIDA, SAIDA_N], {**val, "meses_sem_dado": sem_dado}
