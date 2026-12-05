"""Etapa 2 — Séries mensais de surpresa e de choque monetário de Gomes, Iachan, Ruhe e Santos (2025).

Regras:
  * medida principal: surpresas por reunião, agregadas ao mês;
  * medida alternativa (robustez): choque estrutural mensal recuperado pelos autores no proxy-SVAR,
    normalizado para elevar a Selic em 0,25 p.p. no impacto; disponível de 2003-06 a 2023-12;
  * agrega pela data de medição (`date`, abertura do dia útil seguinte à reunião): é o critério
    dos autores e o coerente com o retorno mensal — reunião no último dia útil do mês só afeta
    os preços no mês seguinte;
  * meses sem reunião recebem zero.
Verificações: número de eventos, convenção de sinal (surpresa > 0 = aperto não antecipado)
e igualdade com a série mensal publicada pelos autores.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..config import CFG, DADOS_PROCESSADOS, ESPECIFICACOES, caminho, periodo

NOME = "surpresa"
TITULO = "Séries mensais de surpresa e de choque monetário; verificações de sinal e agregação"
SAIDA = DADOS_PROCESSADOS / "surpresa_mensal.csv"
SAIDA_EVENTOS = DADOS_PROCESSADOS / "surpresa_eventos.csv"


def entradas() -> list:
    return [caminho("gomes_eventos"), caminho("gomes_mensal")]


def janela() -> tuple[pd.Period, pd.Period]:
    inicios = [periodo(e["inicio"]) for e in ESPECIFICACOES.values()]
    fins = [periodo(e["fim"]) for e in ESPECIFICACOES.values()]
    return min(inicios), max(fins)


def construir() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    ini, fim = janela()
    ev = pd.read_csv(caminho("gomes_eventos"), index_col=0, parse_dates=["date", "meeting_date"])
    ev["mes_medicao"] = ev["date"].dt.to_period("M")
    ev = ev[(ev["mes_medicao"] >= ini) & (ev["mes_medicao"] <= fim)].copy()

    relevantes = ev[(ev["dtarget"] != 0) & (ev["surprise"].abs() > 0.05)]
    meses = pd.period_range(ini, fim, freq="M")
    mensal = ev.groupby("mes_medicao")["surprise"].sum().reindex(meses, fill_value=0.0)
    n_ev = ev.groupby("mes_medicao").size().reindex(meses, fill_value=0)
    base = pd.DataFrame({"surpresa": mensal, "n_eventos": n_ev})
    base.index.name = "mes"

    pub = pd.read_csv(caminho("gomes_mensal"), index_col=0, parse_dates=["date"])
    pub.index = pub["date"].dt.to_period("M")
    comum = pub.index.intersection(meses)
    base["choque"] = pub["shock"].reindex(meses)
    verif = {
        "n_eventos": len(ev),
        "eventos_sem_data_reuniao": int(ev["meeting_date"].isna().sum()),
        "dias_entre_reuniao_e_medicao": sorted((ev["date"] - ev["meeting_date"]).dt.days.unique().tolist()),
        "corr_surpresa_delta_meta": float(ev[["surprise", "dtarget"]].corr().iloc[0, 1]),
        "prop_mesmo_sinal": float((np.sign(relevantes["surprise"]) == np.sign(relevantes["dtarget"])).mean()),
        "meses_comparados_com_autores": len(comum),
        "max_dif_serie_autores": float((mensal.loc[comum] - pub.loc[comum, "surprise"]).abs().max()),
        "reunioes_absorvidas_no_mes_seguinte": int((ev["meeting_date"].dt.to_period("M") != ev["mes_medicao"]).sum()),
        "meses_sem_reuniao": int((n_ev == 0).sum()),
        "choque_meses": int(base["choque"].notna().sum()),
        "choque_inicio": str(base["choque"].first_valid_index()),
        "corr_surpresa_choque": float(base[["surpresa", "choque"]].corr().iloc[0, 1]),
    }
    return base, ev.drop(columns="mes_medicao"), verif


def executar() -> tuple[list, dict]:
    base, ev, v = construir()
    esperado = CFG["dados"]["gomes_n_eventos"]
    if v["n_eventos"] != esperado:
        raise ValueError(f"Esperados {esperado} eventos, encontrados {v['n_eventos']}")
    if v["eventos_sem_data_reuniao"] or v["corr_surpresa_delta_meta"] <= 0 or v["max_dif_serie_autores"] > 1e-9:
        raise ValueError(f"Falha nas verificações da série de surpresas: {v}")
    base.to_csv(SAIDA, float_format="%.6f")
    ev.to_csv(SAIDA_EVENTOS, index=False)
    print(f"  Eventos: {v['n_eventos']} | corr(surpresa, Δmeta) = {v['corr_surpresa_delta_meta']:.3f} | "
          f"mesmo sinal: {v['prop_mesmo_sinal']:.1%} → surpresa > 0 = aperto não antecipado (p.p.)")
    print(f"  Série reconstruída = série dos autores em {v['meses_comparados_com_autores']} meses "
          f"(max|Δ| = {v['max_dif_serie_autores']:.1e}); reuniões de fim de mês no mês seguinte: "
          f"{v['reunioes_absorvidas_no_mes_seguinte']}")
    print(f"  Choque estrutural: {v['choque_meses']} meses a partir de {v['choque_inicio']}; "
          f"corr(surpresa, choque) = {v['corr_surpresa_choque']:.3f}")
    return [SAIDA, SAIDA_EVENTOS], v
