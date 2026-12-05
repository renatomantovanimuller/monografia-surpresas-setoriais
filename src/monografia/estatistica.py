"""Estimadores e procedimentos de inferência usados nas etapas."""
from __future__ import annotations

from math import floor

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from .config import CFG

NIVEL = CFG["inferencia"]["nivel_ic"]
Z = stats.norm.ppf(0.5 + NIVEL / 2)
BOOT = CFG["inferencia"]["bootstrap"]


def nw_lags(t: int) -> int:
    """Defasagem de Newey-West pela regra floor(4 (T/100)^(2/9))."""
    return floor(4 * (t / 100) ** (2 / 9))


def mqo_nw(y: pd.Series, x: pd.Series) -> dict:
    """MQO de y em constante e x. Erro-padrão Newey-West (principal) e HC3 (verificação)."""
    d = pd.concat([y.rename("y"), x.rename("x")], axis=1).dropna()
    X = sm.add_constant(d["x"])
    lags = nw_lags(len(d))
    m = sm.OLS(d["y"], X).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    hc3 = sm.OLS(d["y"], X).fit(cov_type="HC3")
    b, ep = m.params["x"], m.bse["x"]
    return {"coef": b, "ep_nw": ep, "ic_inf": b - Z * ep, "ic_sup": b + Z * ep,
            "p_valor": 2 * stats.norm.sf(abs(b / ep)), "ep_hc3": hc3.bse["x"],
            "alfa": m.params["const"], "ep_alfa_nw": m.bse["const"],
            "r2": m.rsquared, "n_meses": len(d), "nw_lags": lags,
            "inicio": str(d.index.min()), "fim": str(d.index.max())}


def inclinacao(y: np.ndarray, x: np.ndarray) -> float:
    """Inclinação de MQO com constante, ignorando pares com NaN (rápida, para o bootstrap)."""
    ok = ~(np.isnan(y) | np.isnan(x))
    xc = x[ok] - x[ok].mean()
    return float(xc @ (y[ok] - y[ok].mean()) / (xc @ xc))


def holm(p: pd.Series) -> pd.Series:
    """Ajuste de Holm (1979) para múltiplos testes."""
    ordem = p.sort_values()
    m = len(p)
    ajust = np.maximum.accumulate([(m - k) * v for k, v in enumerate(ordem.values)])
    return pd.Series(np.minimum(ajust, 1.0), index=ordem.index).reindex(p.index)


def indices_blocos(t: int, bloco: int, rng: np.random.Generator) -> np.ndarray:
    """Índices de uma réplica do bootstrap em blocos móveis (Künsch, 1989)."""
    n_blocos = int(np.ceil(t / bloco))
    inicios = rng.integers(0, t - bloco + 1, size=n_blocos)
    return np.concatenate([np.arange(i, i + bloco) for i in inicios])[:t]


def p_bootstrap(replicas: np.ndarray) -> float:
    """p-valor bilateral: fração das réplicas do outro lado de zero, multiplicada por 2."""
    return float(min(1.0, 2 * min((replicas <= 0).mean(), (replicas >= 0).mean())))
