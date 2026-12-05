"""Gravação padronizada de tabelas (CSV para máquina, Markdown para leitura) e estilo das figuras."""
from __future__ import annotations

from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import ScalarFormatter  # noqa: E402

from .config import FIGURAS, TABELAS  # noqa: E402

# Paleta categórica validada (ordem fixa): 1 azul, 2 laranja, 3 verde-água.
# Laranja e verde-água têm contraste < 3:1 com o fundo branco, por isso as séries também
# diferem pela forma do marcador e sempre há legenda.
COR = {"principal": "#257de0", "comum": "#f47230", "terceira": "#00b894"}
MARCADOR = {"principal": "o", "comum": "s", "terceira": "D"}
TEXTO, CINZA, GRADE = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
    "font.family": "DejaVu Serif", "font.size": 10,
    "axes.edgecolor": CINZA, "axes.labelcolor": TEXTO, "axes.titlesize": 10.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRADE, "grid.linewidth": 0.6,
    "xtick.color": CINZA, "ytick.color": CINZA, "lines.linewidth": 2,
    "legend.frameon": False,
})


def numero_br(x, casas: int = 3) -> str:
    """Formata número com vírgula decimal e sinal de menos tipográfico."""
    if pd.isna(x):
        return "–"
    if isinstance(x, (int,)) or (isinstance(x, float) and x.is_integer() and casas == 0):
        return f"{int(x)}"
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".").replace("-", "−")


def salvar_tabela(df: pd.DataFrame, nome: str, titulo: str, nota: str = "",
                  casas: dict | int = 3, indice: bool = False) -> list[Path]:
    """Grava `nome`.csv (valores completos) e `nome`.md (formatado em pt-BR)."""
    csv = TABELAS / f"{nome}.csv"
    df.to_csv(csv, index=indice, float_format="%.6f")
    fmt = df.reset_index() if indice else df.copy()
    for col in fmt.columns:
        if pd.api.types.is_float_dtype(fmt[col]):
            c = casas.get(col, 3) if isinstance(casas, dict) else casas
            fmt[col] = fmt[col].map(lambda v, c=c: numero_br(v, c))
    md = TABELAS / f"{nome}.md"
    linhas = [f"**{titulo}**", "", fmt.to_markdown(index=False)]
    if nota:
        linhas += ["", f"*Nota:* {nota}"]
    md.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return [csv, md]


def legenda_abaixo(fig, ax, ncol: int = 3) -> None:
    """Legenda centralizada abaixo dos eixos, fora da área de dados."""
    alcas, rotulos = ax.get_legend_handles_labels()
    fig.legend(alcas, rotulos, loc="lower center", ncol=ncol, fontsize=8, bbox_to_anchor=(0.5, -0.04))
    fig.subplots_adjust(bottom=0.2)


class FormatadorBR(ScalarFormatter):
    """Rótulos dos eixos com vírgula decimal e sinal de menos tipográfico."""

    def __call__(self, x, pos=None):
        return super().__call__(x, pos).replace(".", ",").replace("-", "−")


def _eixos_em_portugues(fig) -> None:
    for ax in fig.axes:
        for eixo in (ax.xaxis, ax.yaxis):
            if type(eixo.get_major_formatter()) is ScalarFormatter:
                eixo.set_major_formatter(FormatadorBR())


def salvar_figura(fig, nome: str) -> Path:
    """Grava a figura com título (relatório) e uma cópia sem título em figuras/documento/,
    para inserção em texto acadêmico com legenda própria."""
    _eixos_em_portugues(fig)
    arquivo = FIGURAS / f"{nome}.png"
    fig.savefig(arquivo)
    if fig._suptitle is not None:
        fig._suptitle.set_text("")
    for ax in fig.axes:
        if ax.get_title(loc="left").startswith("Figura"):
            ax.set_title("", loc="left")
    (FIGURAS / "documento").mkdir(exist_ok=True)
    fig.savefig(FIGURAS / "documento" / f"{nome}.png")
    plt.close(fig)
    return arquivo
