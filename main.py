"""Ponto de entrada único do projeto.

Uso:
    python main.py                 menu interativo: escolha as etapas a rodar
    python main.py 4 5             roda só as etapas 4 e 5
    python main.py 3-6             roda as etapas 3 a 6
    python main.py --tudo          roda as etapas 1 a 8, em ordem
    python main.py --listar        mostra as etapas e o estado das saídas
    python main.py --verificar     confere o hash dos dados brutos e roda os testes de integridade

Cada etapa confere se as entradas existem antes de rodar e grava um registro de auditoria em
resultados/logs/ (hash das entradas e saídas, commit, versões dos pacotes).
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from monografia.config import DADOS_BRUTOS, LOGS, RAIZ  # noqa: E402
from monografia.etapas import ETAPAS  # noqa: E402
from monografia.registro import registrar, sha256  # noqa: E402


def ultimo_registro(nome: str) -> str:
    regs = sorted(LOGS.glob(f"*_{nome}.json"))
    if not regs:
        return "nunca executada"
    t = datetime.strptime(regs[-1].name.split("_")[0], "%Y%m%dT%H%M%SZ")
    return f"última execução {t:%d/%m/%Y %H:%M} UTC"


def listar() -> None:
    print("\nEtapas do pipeline:\n")
    for n, mod in ETAPAS.items():
        faltando = [p for p in mod.entradas() if not Path(p).exists()]
        estado = "pronta para rodar" if not faltando else f"aguarda {len(faltando)} entrada(s)"
        print(f"  {n}. {mod.TITULO}\n     [{ultimo_registro(mod.NOME)}; {estado}]")
    print()


def rodar(numeros: list[int]) -> None:
    for n in numeros:
        mod = ETAPAS[n]
        faltando = [str(Path(p).relative_to(RAIZ)) for p in mod.entradas() if not Path(p).exists()]
        if faltando:
            sys.exit(f"\nEtapa {n} não pode rodar: faltam {faltando}. Rode antes a(s) etapa(s) que as gera(m).")
        print(f"\n=== Etapa {n}: {mod.TITULO} ===")
        inicio, t0 = datetime.now(timezone.utc), time.perf_counter()
        saidas, resumo = mod.executar()
        log = registrar(mod.NOME, mod.entradas(), saidas, inicio, resumo)
        print(f"  {len(saidas)} saída(s) em {time.perf_counter() - t0:.1f} s · registro: {log.relative_to(RAIZ)}")


def interpretar(tokens: list[str]) -> list[int]:
    numeros: list[int] = []
    for tok in tokens:
        for parte in tok.replace(",", " ").split():
            if "-" in parte:
                a, b = map(int, parte.split("-"))
                numeros += list(range(a, b + 1))
            else:
                numeros.append(int(parte))
    invalidos = [n for n in numeros if n not in ETAPAS]
    if invalidos:
        raise ValueError(f"Etapas inexistentes: {invalidos}")
    return sorted(set(numeros), key=numeros.index)


def conferir_hashes() -> bool:
    """Compara cada arquivo bruto com SHA256SUMS.txt (funciona em Windows, macOS e Linux)."""
    ok = True
    for linha in (DADOS_BRUTOS / "SHA256SUMS.txt").read_text().splitlines():
        esperado, nome = linha.split(maxsplit=1)
        atual = sha256(DADOS_BRUTOS / nome.strip().lstrip("*"))
        ok &= atual == esperado
        print(f"  {'OK   ' if atual == esperado else 'FALHA'} {nome.strip()}")
    return ok


def verificar() -> None:
    print("Hash dos dados brutos:")
    if not conferir_hashes():
        sys.exit("Algum arquivo de data/raw difere do registrado em SHA256SUMS.txt.")
    print("\nTestes de integridade:")
    subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=RAIZ, check=True)


def menu() -> None:
    listar()
    resposta = input("Quais etapas rodar? (ex.: 4 5 | 3-6 | tudo | enter para sair): ").strip().lower()
    if not resposta:
        return
    rodar(list(ETAPAS) if resposta == "tudo" else interpretar([resposta]))


def main() -> None:
    p = argparse.ArgumentParser(description="Pipeline da monografia (surpresas monetárias e setores da B3).")
    p.add_argument("etapas", nargs="*", help="números das etapas (ex.: 4 5 ou 3-6)")
    p.add_argument("--tudo", action="store_true", help="roda todas as etapas em ordem")
    p.add_argument("--listar", action="store_true", help="lista as etapas e o estado de cada uma")
    p.add_argument("--verificar", action="store_true", help="confere hashes e roda os testes")
    a = p.parse_args()
    if a.listar:
        listar()
    elif a.verificar:
        verificar()
    elif a.tudo:
        rodar(list(ETAPAS))
    elif a.etapas:
        rodar(interpretar(a.etapas))
    else:
        menu()


if __name__ == "__main__":
    main()
