"""Etapa 7 — Robustez (roteiro 4.8 e 5.6), aplicada a cada especificação:

  * sem os k meses de maior |S| (k em config.yaml);
  * só meses com reunião do Copom (exclui os meses com S = 0 por ausência de reunião).
Repete o Passo 4 (com bootstrap) em cada variante e compara com a estimação base.
"""
from __future__ import annotations

import pandas as pd

from .. import dados
from ..comparacao import comparar
from ..config import CFG, ESPECIFICACOES, SETORES, recortar, rotulo_especificacao
from ..saidas import CINZA, COR, MARCADOR, legenda_abaixo, plt, salvar_figura, salvar_tabela

NOME = "robustez"
TITULO = "Robustez — sem as maiores surpresas e só meses com reunião"


def entradas() -> list:
    return [dados.BASE]


def variantes(b: pd.DataFrame) -> dict:
    rob = CFG["robustez"]
    out = {"Base": b}
    k = rob.get("excluir_maiores_surpresas")
    if k:
        out[f"Sem os {k} meses de maior |S|"] = b.drop(b["surpresa"].abs().nlargest(k).index)
    if rob.get("so_meses_com_reuniao"):
        out["Só meses com reunião"] = b[b["n_eventos"] > 0]
    return out


def executar() -> tuple[list, dict]:
    base = dados.carregar()
    tabs, conjs, excluidos = [], [], {}
    for e in ESPECIFICACOES:
        b = recortar(base, e)
        for nome, bv in variantes(b).items():
            t, c = comparar(bv, nome)
            t.insert(0, "Especificação", rotulo_especificacao(e))
            c = {"Especificação": rotulo_especificacao(e), **c}
            tabs.append(t)
            conjs.append(c)
            if nome.startswith("Sem os"):
                excluidos[e] = [str(p) for p in b.index.difference(bv.index)]
            print(f"  {rotulo_especificacao(e)} | {nome}: γₘ = {c['gamma_m']:.2f} (p = {c['gamma_m_p']:.3f}); "
                  f"Wald dif. = 0: p = {c['p_wald']:.4f}")
    comp, conj = pd.concat(tabs, ignore_index=True), pd.DataFrame(conjs)

    tab = comp.rename(columns={"variante": "Variante", "setor": "Setor", "n_meses": "Meses", "gamma_obs": "γᵢ",
                               "beta": "βᵢ", "diferenca": "Diferença", "dif_ic_inf": "Dif. IC inf.",
                               "dif_ic_sup": "Dif. IC sup.", "dif_p_holm": "p (Holm)"})
    saidas = salvar_tabela(tab[["Especificação", "Variante", "Setor", "Meses", "γᵢ", "βᵢ", "Diferença",
                                "Dif. IC inf.", "Dif. IC sup.", "p (Holm)"]], "t10_robustez_setores",
                           "Tabela 10 — Robustez: diferença γᵢ − βᵢγₘ por setor", casas={"p (Holm)": 4})
    tc = conj.rename(columns={"variante": "Variante", "n_meses": "Meses", "gamma_m": "γₘ", "gamma_m_ep_nw": "EP γₘ (NW)",
                              "gamma_m_p": "p γₘ", "wald_diferencas_zero": "Wald (dif. = 0)", "p_wald": "p (Wald)"})
    saidas += salvar_tabela(tc[["Especificação", "Variante", "Meses", "γₘ", "EP γₘ (NW)", "p γₘ", "Wald (dif. = 0)", "p (Wald)"]],
                            "t11_robustez_conjunta", "Tabela 11 — Robustez: mercado agregado e teste conjunto",
                            "Meses excluídos (maior |S|): " + "; ".join(f"{rotulo_especificacao(e)}: {', '.join(v)}"
                                                                        for e, v in excluidos.items()),
                            casas={"p γₘ": 4, "p (Wald)": 4})

    cores = dict(zip(variantes(recortar(base, "principal")).keys(), ["principal", "comum", "terceira"]))
    fig, eixos = plt.subplots(1, len(ESPECIFICACOES), figsize=(10, 4.6), sharex=True, sharey=True)
    for ax, e in zip(eixos, ESPECIFICACOES):
        ce = comp[comp["Especificação"] == rotulo_especificacao(e)]
        for k, (nome, chave) in enumerate(cores.items()):
            cv = ce[ce["variante"] == nome].set_index("setor").loc[SETORES[::-1]]
            ys = [i + (k - 1) * 0.22 for i in range(len(SETORES))]
            for yv, (_, r) in zip(ys, cv.iterrows()):
                ax.plot([r["dif_ic_inf"], r["dif_ic_sup"]], [yv, yv], color=COR[chave], linewidth=1.8)
            ax.scatter(cv["diferenca"], ys, color=COR[chave], marker=MARCADOR[chave], s=26, zorder=3,
                       edgecolor="white", linewidth=0.6, label=nome)
        ax.axvline(0, color=CINZA, linewidth=0.8)
        ax.set_yticks(range(len(SETORES)), SETORES[::-1])
        ax.grid(axis="y", visible=False)
        ax.set_title(rotulo_especificacao(e), loc="left")
        ax.set_xlabel("Diferença γᵢ − βᵢγₘ (p.p.), IC 95% bootstrap")
    legenda_abaixo(fig, eixos[0], ncol=3)
    fig.suptitle("Figura 7 — Robustez da diferença em relação ao beta", x=0.02, ha="left", fontsize=11)
    saidas.append(salvar_figura(fig, "f07_robustez"))
    return saidas, {"conjunto": conj.to_dict("records"), "meses_excluidos": excluidos}
