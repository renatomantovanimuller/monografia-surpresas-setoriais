"""Etapas do pipeline, na ordem de execução. Cada módulo expõe NOME, TITULO, entradas() e executar()."""
from . import (e01_retornos, e02_surpresa, e03_descritivas, e04_betas, e05_respostas, e06_comparacao,
               e07_robustez, e08_choque, e09_relatorio)

ETAPAS = {
    1: e01_retornos,
    2: e02_surpresa,
    3: e03_descritivas,
    4: e04_betas,
    5: e05_respostas,
    6: e06_comparacao,
    7: e07_robustez,
    8: e08_choque,
    9: e09_relatorio,
}
