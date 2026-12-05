"""Passo 4: resposta observada (γᵢ) × resposta implícita pelo beta (βᵢγₘ).

Para cada setor, na mesma amostra, com X = surpresa (principal) ou choque estrutural (robustez):
    γₘ : MQO de Rₘ (bruto, %) em X          γᵢ : MQO de Rᵢ (bruto, %) em X
    βᵢ : MQO de Rᵢ − Rf em Rₘ − Rf           dᵢ = γᵢ − βᵢγₘ
Inferência de dᵢ por bootstrap em blocos móveis de meses (linhas inteiras da base: preserva a
correlação entre setores e no tempo); IC por percentis; p-valor bilateral; ajuste de Holm;
teste conjunto H0: todos os dᵢ = 0 (Wald com a covariância bootstrap, qui-quadrado com 7 gl).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from .config import SETORES
from .estatistica import BOOT, NIVEL, holm, inclinacao, indices_blocos, mqo_nw, p_bootstrap

COLUNAS = ["X", "Mercado", "Mercado_exc"] + SETORES + [s + "_exc" for s in SETORES]


def _pontos(m: np.ndarray) -> np.ndarray:
    c = {nome: k for k, nome in enumerate(COLUNAS)}
    S, gm = m[:, c["X"]], inclinacao(m[:, c["Mercado"]], m[:, c["X"]])
    out = [gm]
    for s in SETORES:
        gi = inclinacao(m[:, c[s]], S)
        bi = inclinacao(m[:, c[s + "_exc"]], m[:, c["Mercado_exc"]])
        out += [gi, bi, gi - bi * gm]
    return np.array(out)


def comparar(base: pd.DataFrame, rotulo: str, regressor: str = "surpresa") -> tuple[pd.DataFrame, dict]:
    base = base.assign(X=base[regressor])
    m = base[COLUNAS].to_numpy(dtype=float)
    est = _pontos(m)
    rng = np.random.default_rng(BOOT["semente"])
    reps = np.array([_pontos(m[indices_blocos(len(m), BOOT["bloco_meses"], rng)])
                     for _ in range(BOOT["replicacoes"])])
    a = (1 - NIVEL) / 2 * 100
    gm, gm_nw = est[0], mqo_nw(base["Mercado"], base["X"])

    linhas = []
    for k, s in enumerate(SETORES):
        j = 1 + 3 * k
        gi_nw = mqo_nw(base[s], base["X"])
        imp_b, dif_b = reps[:, j + 1] * reps[:, 0], reps[:, j + 2]
        linhas.append({
            "variante": rotulo, "setor": s, "n_meses": gi_nw["n_meses"],
            "gamma_obs": est[j], "gamma_ic_inf": gi_nw["ic_inf"], "gamma_ic_sup": gi_nw["ic_sup"],
            "beta": est[j + 1], "implicita": est[j + 1] * gm,
            "implicita_ic_inf": np.percentile(imp_b, a), "implicita_ic_sup": np.percentile(imp_b, 100 - a),
            "diferenca": est[j + 2], "dif_ep_boot": dif_b.std(ddof=1),
            "dif_ic_inf": np.percentile(dif_b, a), "dif_ic_sup": np.percentile(dif_b, 100 - a),
            "dif_p_boot": p_bootstrap(dif_b),
        })
    tab = pd.DataFrame(linhas)
    tab["dif_p_holm"] = holm(tab.set_index("setor")["dif_p_boot"]).values

    idx = [1 + 3 * k + 2 for k in range(len(SETORES))]
    d, V = est[idx], np.cov(reps[:, idx], rowvar=False)
    wald = float(d @ np.linalg.solve(V, d))
    rho, p_rho = stats.spearmanr(tab["gamma_obs"], tab["implicita"])
    conj = {"variante": rotulo, "n_meses": len(base), "gamma_m": gm, "gamma_m_ep_nw": gm_nw["ep_nw"],
            "gamma_m_p": gm_nw["p_valor"],
            "gamma_m_ic_boot_inf": np.percentile(reps[:, 0], a), "gamma_m_ic_boot_sup": np.percentile(reps[:, 0], 100 - a),
            "wald_diferencas_zero": wald, "gl": len(idx), "p_wald": float(stats.chi2.sf(wald, len(idx))),
            "spearman_obs_vs_implicita": float(rho), "p_spearman": float(p_rho)}
    return tab, conj
