"""Confere a versão mínima do macOS que a aplicação construída exige.

    python app/macos_minimo.py "dist/Leis de Portugal.app" --maximo 14.0

Lê os cabeçalhos Mach-O de todos os ficheiros da .app (LC_BUILD_VERSION ou LC_VERSION_MIN_MACOSX)
e escreve as arquiteturas e a versão mais exigente. Sai com erro se algum ficheiro pedir um macOS
mais recente do que `--maximo`: uma biblioteca compilada no runner (que corre o macOS mais recente)
pode exigir essa versão e deixar de carregar nos Macs mais antigos sem ninguém dar por isso.
"""

from __future__ import annotations

import argparse
import collections
import struct
import sys
from pathlib import Path


CPU = {7: "i386", 0x01000007: "x86_64", 12: "arm", 0x0100000C: "arm64"}
LC_VERSION_MIN_MACOSX = 0x24
LC_BUILD_VERSION = 0x32


def _versao(v: int) -> tuple[int, int]:
    return v >> 16, (v >> 8) & 0xFF


def _fatia(d: bytes, off: int) -> tuple[str, tuple[int, int] | None] | None:
    magic = struct.unpack_from("<I", d, off)[0]
    if magic not in (0xFEEDFACF, 0xFEEDFACE):
        return None
    cpu, _, _, ncmds, _, _ = struct.unpack_from("<iiIIII", d, off + 4)
    p = off + (32 if magic == 0xFEEDFACF else 28)
    minimo = None
    for _ in range(ncmds):
        cmd, tamanho = struct.unpack_from("<II", d, p)
        if cmd == LC_BUILD_VERSION:
            minimo = _versao(struct.unpack_from("<I", d, p + 12)[0])
        elif cmd == LC_VERSION_MIN_MACOSX:
            minimo = _versao(struct.unpack_from("<I", d, p + 8)[0])
        p += tamanho
    return CPU.get(cpu, hex(cpu)), minimo


def ler(f: Path) -> list[tuple[str, tuple[int, int] | None]]:
    """Arquitetura e macOS mínimo de cada fatia de um ficheiro Mach-O (vazio se não for Mach-O)."""
    with f.open("rb") as h:
        if h.read(4) not in (b"\xca\xfe\xba\xbe", b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe"):
            return []
    d = f.read_bytes()
    if struct.unpack_from(">I", d, 0)[0] == 0xCAFEBABE:  # binário universal
        n = struct.unpack_from(">I", d, 4)[0]
        if n > 20:  # o mesmo número mágico das classes Java
            return []
        fatias = (_fatia(d, struct.unpack_from(">iiIII", d, 8 + 20 * i)[2]) for i in range(n))
    else:
        fatias = (_fatia(d, 0),)
    return [x for x in fatias if x]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("app", type=Path)
    ap.add_argument("--maximo", default="14.0", help="macOS mais recente que se aceita como mínimo (por omissão, 14.0)")
    args = ap.parse_args(argv)
    maximo = tuple(int(x) for x in args.maximo.split("."))[:2]

    arquiteturas: collections.Counter[str] = collections.Counter()
    acima = []
    mais_exigente = (0, 0)
    for f in sorted(args.app.rglob("*")):
        if not f.is_file() or f.is_symlink():
            continue
        fatias = ler(f)
        if not fatias:
            continue
        arquiteturas["+".join(sorted(a for a, _ in fatias))] += 1
        for _, minimo in fatias:
            if minimo and minimo > mais_exigente:
                mais_exigente = minimo
            if minimo and minimo > maximo:
                acima.append((minimo, f.relative_to(args.app)))

    print(f"Ficheiros Mach-O por arquitetura: {dict(arquiteturas)}")
    print(f"macOS mínimo mais exigente: {mais_exigente[0]}.{mais_exigente[1]} (aceita-se até {args.maximo})")
    for minimo, f in acima:
        print(f"  ACIMA: {minimo[0]}.{minimo[1]} {f}")
    if not arquiteturas:
        print("Nenhum ficheiro Mach-O: a .app não está onde se esperava.")
        return 1
    return 1 if acima else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
