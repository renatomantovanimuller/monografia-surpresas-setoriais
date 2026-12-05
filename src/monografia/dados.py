"""Base mensal analítica (retornos em % e surpresa em p.p.), usada por todas as etapas de estimação."""
from __future__ import annotations

import pandas as pd

from .config import DADOS_PROCESSADOS, SETORES

BASE = DADOS_PROCESSADOS / "base_mensal.csv"


def montar() -> pd.DataFrame:
    ret = pd.read_csv(DADOS_PROCESSADOS / "retornos_mensais.csv", index_col="mes")
    sur = pd.read_csv(DADOS_PROCESSADOS / "surpresa_mensal.csv", index_col="mes")
    base = (ret * 100).join(sur, how="inner")          # retornos em pontos percentuais
    base.index = pd.PeriodIndex(base.index, freq="M")
    for col in SETORES + ["Mercado"]:
        base[f"{col}_exc"] = base[col] - base["Risk_Free"]
    return base


def carregar() -> pd.DataFrame:
    base = pd.read_csv(BASE, index_col="mes")
    base.index = pd.PeriodIndex(base.index, freq="M")
    return base
