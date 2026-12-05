"""Etapa 9 — Relatório consolidado (resultados/RELATORIO.md) com todas as tabelas, figuras e metadados."""
from __future__ import annotations

from datetime import datetime, timezone

from ..config import CFG, DADOS_BRUTOS, FIGURAS, RAIZ, TABELAS
from ..registro import commit_git, sha256, versoes

NOME = "relatorio"
TITULO = "Relatório consolidado (resultados/RELATORIO.md)"
SAIDA = RAIZ / "resultados" / "RELATORIO.md"

SECOES = [
    ("Dados e surpresas", ["t01_descritivas_surpresa", "t02_maiores_surpresas", "t03_descritivas_retornos"],
     ["f01_surpresa_tempo", "f02_histograma", "f03_dispersao_mercado"]),
    ("Passo 3 — Betas", ["t04_betas"], ["f04_betas"]),
    ("Passos 1 e 2 — Respostas à surpresa", ["t05_respostas", "t06_teste_igualdade"], ["f05_respostas"]),
    ("Passo 4 — Comparação com o beta", ["t07_comparacao_beta", "t08_testes_conjuntos", "t09_delta_condicional"],
     ["f06_45graus"]),
    ("Robustez amostral", ["t11_robustez_conjunta", "t10_robustez_setores"], ["f07_robustez"]),
    ("Robustez — choque estrutural × surpresa", ["t16_estabilidade_desvios", "t12_choque_propriedades", "t15_choque_testes_conjuntos",
                                                  "t14_choque_comparacao_beta", "t13_choque_respostas"],
     ["f08_surpresa_choque", "f09_choque_diferencas"]),
]


def entradas() -> list:
    return [TABELAS / f"{t}.md" for _, ts, _ in SECOES for t in ts]


def executar() -> tuple[list, dict]:
    b = CFG["inferencia"]["bootstrap"]
    partes = [
        "# Relatório de resultados",
        "",
        f"Gerado em {datetime.now(timezone.utc):%d/%m/%Y %H:%M} UTC · commit `{commit_git()}` · "
        f"bootstrap: {b['replicacoes']} réplicas, blocos de {b['bloco_meses']} meses, semente {b['semente']}.",
        "",
        "Arquivo gerado automaticamente por `python main.py 9`. Não editar à mão.",
        "",
        "## Especificações",
        "",
    ]
    partes += [f"- **{k}**: {v['inicio']} a {v['fim']} — {v['descricao']}" for k, v in CFG["especificacoes"].items()]
    for titulo, tabelas, figuras in SECOES:
        partes += ["", f"## {titulo}", ""]
        for f in figuras:
            partes += [f"![{f}](figuras/{f}.png)", ""]
        for t in tabelas:
            arq = TABELAS / f"{t}.md"
            partes += [arq.read_text(encoding="utf-8") if arq.exists() else f"*({t} ainda não gerada)*", ""]
    partes += ["## Integridade dos dados brutos", "", "| Arquivo | SHA-256 |", "|---|---|"]
    partes += [f"| `{p.name}` | `{sha256(p)}` |" for p in sorted(DADOS_BRUTOS.iterdir()) if p.suffix in {".csv", ".xls"}]
    partes += ["", "## Ambiente", "", "| Pacote | Versão |", "|---|---|"]
    partes += [f"| {k} | {v} |" for k, v in versoes().items()]
    SAIDA.write_text("\n".join(partes) + "\n", encoding="utf-8")
    print(f"  Relatório: {SAIDA.relative_to(RAIZ)}")
    return [SAIDA], {"figuras": len(list(FIGURAS.glob('*.png'))), "tabelas": len(list(TABELAS.glob('*.md')))}
