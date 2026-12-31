#!/usr/bin/env python3
"""Metodo 10: bloque hijo XOR (Emanuel).

Se eligen dos bloques padre A y B, bloques chicos de 16 KB.
El hijo es A xor B. Se comprime con xz el hijo contra cada
padre (padre+hijo en un flujo) y se mira cuanto suma el hijo
sobre cada padre. Se queda el padre que mejor ganancia da.
Comparacion: guardar A+B directo en un flujo xz.

Uso: python3 xor_hijo.py ../../tests/png/*.png
"""

import subprocess
import sys

BLOQUE = 16384
POS = 10


def xz(datos):
    return len(subprocess.run(
        ["xz", "-c", "--format=xz", "--lzma2=dict=64MiB,lc=4,pb=0"],
        input=datos, capture_output=True).stdout)


def main():
    archivos = [open(r, "rb").read() for r in sys.argv[1:]]
    bloques = [f[POS * BLOQUE:(POS + 1) * BLOQUE] for f in archivos]
    for a, b in [(0, 1), (0, 2), (1, 2), (3, 4), (5, 6)]:
        A, B = bloques[a], bloques[b]
        hijo = bytes(x ^ y for x, y in zip(A, B))
        xa, xb, xh = xz(A), xz(B), xz(hijo)
        xah, xbh, xab = xz(A + hijo), xz(B + hijo), xz(A + B)
        print(f"padres {a}-{b}: xzA {xa} xzB {xb} xzHijo {xh} "
              f"A+hijo {xah} B+hijo {xbh} A+B {xab}")
        print(f"  hijo contra A suma {xah - xa}, contra B suma "
              f"{xbh - xb}, mejor padre+hijo {min(xah, xbh)} "
              f"contra A+B {xab}")


if __name__ == "__main__":
    main()
