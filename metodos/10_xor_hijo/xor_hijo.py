#!/usr/bin/env python3
"""Metodo 10: bloque hijo XOR, con el xz de Emanuel.

xz es el metodo de Emanuel (el 03): diferencia por valor
contra una referencia, codificada estilo Huffman. No LZMA.

Dos bloques padre A y B, chicos (16 KB). El hijo es A xor B.
Se comprime el hijo contra cada padre con el metodo de
Emanuel y gana el padre de menor costo. Tambien se prueba
rotar el padre B antes del xor.

Uso: python3 xor_hijo.py ../../tests/png/*.png
"""

import sys

import numpy as np

BLOQUE = 16384
POS = 10


def entropia(diferencias):
    conteo = np.bincount(diferencias, minlength=256)
    conteo = conteo[conteo > 0]
    p = conteo / conteo.sum()
    return float(-(p * np.log2(p)).sum())


def costo_xz(parte, referencia):
    """Metodo de Emanuel: diferencia por valor, Huffman.

    Prueba directo y opuesto, devuelve bits/byte.
    """
    mejor = 9.0
    for opuesto in (False, True):
        base = (255 - referencia) if opuesto else referencia
        difs = ((parte.astype(np.int16) - base.astype(np.int16))
                % 256).astype(np.uint8)
        mejor = min(mejor, entropia(difs))
    return mejor


def main():
    archivos = [open(r, "rb").read() for r in sys.argv[1:]]
    A = np.frombuffer(
        archivos[0][POS * BLOQUE:(POS + 1) * BLOQUE], dtype=np.uint8)
    B = np.frombuffer(
        archivos[1][POS * BLOQUE:(POS + 1) * BLOQUE], dtype=np.uint8)

    hijo = np.bitwise_xor(A, B)
    print(f"hijo contra padre A: {costo_xz(hijo, A):.3f} bits/byte")
    print(f"hijo contra padre B: {costo_xz(hijo, B):.3f} bits/byte")

    for nombre, rot in (("mitad", len(B) // 2),
                        ("cuarto", len(B) // 4),
                        ("1 byte", 1)):
        B_rotado = np.roll(B, rot)
        hijo = np.bitwise_xor(A, B_rotado)
        print(f"B rotado {nombre}: hijo contra A "
              f"{costo_xz(hijo, A):.3f}, contra B "
              f"{costo_xz(hijo, B):.3f}, contra B rotado "
              f"{costo_xz(hijo, B_rotado):.3f} bits/byte")


if __name__ == "__main__":
    main()
