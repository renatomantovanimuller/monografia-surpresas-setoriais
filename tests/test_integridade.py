"""Testes de integridade: garantem que os dados e as transformações são os que a monografia descreve.

Rodar com `python main.py --verificar` (ou `python -m pytest -q tests`).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from monografia.config import CFG, ESPECIFICACOES, SETORES, periodo  # noqa: E402
from monografia.estatistica import holm, inclinacao, nw_lags  # noqa: E402
from monografia.etapas import e01_retornos, e02_surpresa  # noqa: E402


@pytest.fixture(scope="module")
def retornos():
    return e01_retornos.construir()


@pytest.fixture(scope="module")
def surpresa():
    return e02_surpresa.construir()


def test_agregacao_mensal_reproduz_arquivo_do_nefin(retornos):
    _, _, val = retornos
    assert val["meses_comparados_com_arquivo_mensal"] > 250
    assert val["max_dif_rf"] < 1e-12
    assert val["max_dif_mercado_excesso"] < 1e-12


def test_so_construcao_tem_meses_sem_dado_na_amostra(retornos):
    mensal, _, _ = retornos
    ini, fim = periodo(ESPECIFICACOES["principal"]["inicio"]), periodo(ESPECIFICACOES["principal"]["fim"])
    m = mensal.loc[ini:fim]
    assert len(m) == 252
    assert m.drop(columns="Construção").notna().all().all()
    assert m["Construção"].first_valid_index() == periodo("2007-02") == periodo(ESPECIFICACOES["comum"]["inicio"])


def test_numero_de_eventos_e_datas(surpresa):
    _, ev, v = surpresa
    assert v["n_eventos"] == CFG["dados"]["gomes_n_eventos"] == 179
    assert v["eventos_sem_data_reuniao"] == 0
    assert set(v["dias_entre_reuniao_e_medicao"]) <= {1, 2, 3, 4}


def test_convencao_de_sinal(surpresa):
    _, _, v = surpresa
    assert v["corr_surpresa_delta_meta"] > 0.5
    assert v["prop_mesmo_sinal"] > 0.9


def test_serie_mensal_igual_a_dos_autores(surpresa):
    base, _, v = surpresa
    assert v["max_dif_serie_autores"] < 1e-9
    assert len(base) == 252 and (base.loc[base["n_eventos"] == 0, "surpresa"] == 0).all()


def test_reuniao_de_fim_de_mes_vai_para_o_mes_seguinte(surpresa):
    base, ev, _ = surpresa
    ago11 = ev[ev["meeting_date"] == "2011-08-31"]
    assert len(ago11) == 1 and ago11["date"].dt.month.iloc[0] == 9
    assert base.loc[periodo("2011-09"), "surpresa"] == pytest.approx(ago11["surprise"].iloc[0] + 0, abs=1)


def test_setores_e_especificacoes():
    assert len(SETORES) == 7
    assert set(ESPECIFICACOES) == {"principal", "comum"}


def test_funcoes_estatisticas():
    rng = np.random.default_rng(0)
    x = rng.normal(size=500)
    y = 2.0 + 1.5 * x + rng.normal(scale=0.1, size=500)
    assert inclinacao(y, x) == pytest.approx(1.5, abs=0.02)
    assert nw_lags(252) == 4
    p = pd.Series([0.01, 0.04, 0.03], index=list("abc"))
    assert holm(p).round(4).to_dict() == {"a": 0.03, "b": 0.06, "c": 0.06}


def test_choque_estrutural(surpresa):
    base, _, v = surpresa
    assert v["choque_meses"] == 247 and v["choque_inicio"] == "2003-06"
    assert base.loc[:periodo("2003-05"), "choque"].isna().all()
    assert base.loc[periodo("2003-06"):, "choque"].notna().all()
    assert (base.loc[periodo("2003-06"):, "choque"] != 0).all()     # choque definido em todo mês
    assert 0.2 < v["corr_surpresa_choque"] < 0.5                    # relacionadas, mas medidas distintas
