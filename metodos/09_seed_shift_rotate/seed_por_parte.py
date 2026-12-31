#!/usr/bin/env python3
"""Seed shift/rotate por parte, no solido (Emanuel).

Cada archivo se parte en 10. Para cada parte se prueban
seeds 0..4: la seed genera un shift circular de bytes y una
rotacion de bits de esa parte, se comprime con xz y gana la
seed mas chica. Seed 0 es sin transformar.

Uso: python3 seed_por_parte.py ../../tests/png/*.png
"""

import collections
import random
import subprocess
import sys


def xz(datos):
    return len(subprocess.run(
        ["xz", "-c", "--format=xz", "--lzma2=dict=64MiB,lc=4,pb=0"],
        input=datos, capture_output=True).stdout)


def rotar(x, r):
    return ((x << r) | (x >> (8 - r))) & 255 if r else x


def transformar(parte, seed):
    if seed == 0:
        return parte
    rng = random.Random(seed)
    shift = rng.randrange(len(parte))
    rot = rng.randrange(8)
    parte = parte[shift:] + parte[:shift]
    return bytes(rotar(x, rot) for x in parte) if rot else parte


def main():
    archivos = [open(r, "rb").read() for r in sys.argv[1:]]
    total_sin = 0
    total_mejor = 0
    gana = collections.Counter()
    for datos in archivos:
        tam = (len(datos) + 9) // 10
        for p in range(10):
            parte = datos[p * tam:(p + 1) * tam]
            if not parte:
                continue
            costos = {s: xz(transformar(parte, s)) for s in range(5)}
            total_sin += costos[0]
            mejor = min(costos, key=costos.get)
            total_mejor += costos[mejor]
            gana[mejor] += 1
    print(f"xz por parte sin seed: {total_sin} B")
    print(f"xz por parte mejor seed 0-4: {total_mejor} B")
    print(f"seed ganadora por parte: {dict(gana)}")


if __name__ == "__main__":
    main()
