#!/usr/bin/env python3
"""Seed que shiftea y rota bloques antes de xz (Emanuel).

La seed es un numero de entrada. Con ella se genera, bloque
por bloque, un shift circular de bytes y una rotacion de
bits por byte. Se transforma todo y se comprime con xz.
Para recuperar se aplica la transformacion inversa con la
misma seed, asi que solo hay que guardar la seed.

Uso: python3 seed_shift_rotate.py ../../tests/png/*.png
"""

import random
import subprocess
import sys

BLOQUE = 65536


def rotar_byte(x, r):
    return ((x << r) | (x >> (8 - r))) & 255 if r else x


def transformar(datos, seed):
    rng = random.Random(seed)
    salida = bytearray()
    for i in range(0, len(datos), BLOQUE):
        b = datos[i:i + BLOQUE]
        shift = rng.randrange(len(b)) if b else 0
        rot = rng.randrange(8)
        b = b[shift:] + b[:shift]
        if rot:
            b = bytes(rotar_byte(x, rot) for x in b)
        salida += b
    return bytes(salida)


def xz(datos):
    return len(subprocess.run(
        ["xz", "-c", "--format=xz", "--lzma2=dict=64MiB,lc=4,pb=0"],
        input=datos, capture_output=True).stdout)


def main():
    datos = b"".join(open(r, "rb").read() for r in sys.argv[1:])
    print(f"sin seed: {xz(datos)} B")
    for seed in (1, 2, 3, 42, 1234):
        print(f"seed {seed}: {xz(transformar(datos, seed))} B")


if __name__ == "__main__":
    main()
