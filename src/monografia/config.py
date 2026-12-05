"""Caminhos do projeto e leitura do config.yaml."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml

RAIZ = Path(__file__).resolve().parents[2]
DADOS_BRUTOS = RAIZ / "data" / "raw"
DADOS_PROCESSADOS = RAIZ / "data" / "processed"
TABELAS = RAIZ / "resultados" / "tabelas"
FIGURAS = RAIZ / "resultados" / "figuras"
LOGS = RAIZ / "resultados" / "logs"
ARQUIVO_CONFIG = RAIZ / "config.yaml"

for _pasta in (DADOS_PROCESSADOS, TABELAS, FIGURAS, LOGS):
    _pasta.mkdir(parents=True, exist_ok=True)


def carregar_config() -> dict:
    return yaml.safe_load(ARQUIVO_CONFIG.read_text(encoding="utf-8"))


CFG = carregar_config()
SETORES: list[str] = list(CFG["setores"].values())
ESPECIFICACOES: dict = CFG["especificacoes"]


def caminho(chave: str) -> Path:
    """Caminho absoluto de um arquivo de dados declarado em config.yaml > dados."""
    return RAIZ / CFG["dados"][chave]


def periodo(texto: str) -> pd.Period:
    return pd.Period(texto, freq="M")


def recortar(base: pd.DataFrame, especificacao: str) -> pd.DataFrame:
    """Restringe a base mensal ao período de uma especificação do config."""
    esp = ESPECIFICACOES[especificacao]
    return base.loc[periodo(esp["inicio"]):periodo(esp["fim"])]


def rotulo_especificacao(especificacao: str) -> str:
    esp = ESPECIFICACOES[especificacao]
    ini, fim = periodo(esp["inicio"]), periodo(esp["fim"])
    nome = {"principal": "Principal", "comum": "Amostra comum"}.get(especificacao, especificacao)
    return f"{nome} ({ini.strftime('%m/%Y')}–{fim.strftime('%m/%Y')})"
