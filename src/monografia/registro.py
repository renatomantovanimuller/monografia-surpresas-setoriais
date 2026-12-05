"""Trilha de auditoria: cada etapa executada grava um registro JSON com entradas, saídas e versões."""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

from .config import ARQUIVO_CONFIG, LOGS, RAIZ

PACOTES = ["pandas", "numpy", "statsmodels", "scipy", "matplotlib", "PyYAML", "xlrd"]


def sha256(arquivo: Path) -> str:
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def commit_git() -> str | None:
    try:
        saida = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ,
                               capture_output=True, text=True, check=True).stdout.strip()
        sujo = subprocess.run(["git", "status", "--porcelain", "--", "src", "config.yaml", "main.py"],
                              cwd=RAIZ, capture_output=True, text=True).stdout.strip()
        return saida + ("-modificado" if sujo else "")
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def versoes() -> dict:
    out = {"python": platform.python_version()}
    for p in PACOTES:
        try:
            out[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            out[p] = None
    return out


def _relativo(p: Path) -> str:
    return str(Path(p).resolve().relative_to(RAIZ))


def registrar(etapa: str, entradas: list[Path], saidas: list[Path], inicio: datetime, resumo: dict) -> Path:
    registro = {
        "etapa": etapa,
        "inicio_utc": inicio.isoformat(timespec="seconds"),
        "fim_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "commit_git": commit_git(),
        "config_sha256": sha256(ARQUIVO_CONFIG),
        "entradas": {_relativo(p): sha256(p) for p in entradas if Path(p).exists()},
        "saidas": {_relativo(p): sha256(p) for p in saidas if Path(p).exists()},
        "resumo": resumo,
        "versoes": versoes(),
    }
    arquivo = LOGS / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}_{etapa}.json"
    arquivo.write_text(json.dumps(registro, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return arquivo
