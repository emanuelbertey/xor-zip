#!/usr/bin/env python3
"""Metodo 09 = algoritmo del 03 + seed shift/rotate.

Igual que el 03: cada archivo en 10 partes, cada parte pasea
por todas las referencias (misma parte de los demas), directo
y opuesto, diferencia estilo Huffman.

Lo nuevo: antes de comparar, la referencia se transforma con
una seed: shift circular de bytes + rotacion de bits. Se
prueban seeds 0..19 por referencia y gana la combinacion de
menor costo. Seed 0 es sin transformar, o sea el 03 puro.

Uso: python3 seed_sobre_03.py ../../tests/png/*.png
"""

import random
import sys

import numpy as np

SEEDS = range(20)


def entropia(diferencias):
    conteo = np.bincount(diferencias, minlength=256)
    conteo = conteo[conteo > 0]
    p = conteo / conteo.sum()
    return float(-(p * np.log2(p)).sum())


def rotar(a, r):
    if r == 0:
        return a
    return ((a.astype(np.uint16) << r)
            | (a.astype(np.uint16) >> (8 - r))).astype(np.uint8)


def transformar(ref, seed):
    if seed == 0:
        return ref
    rng = random.Random(seed)
    shift = rng.randrange(len(ref))
    rot = rng.randrange(8)
    return rotar(np.roll(ref, shift), rot)


def partir(datos, partes=10):
    tam = (len(datos) + partes - 1) // partes
    return [datos[p * tam:(p + 1) * tam] for p in range(partes)]


def main():
    archivos = [np.frombuffer(open(r, "rb").read(), dtype=np.uint8)
                for r in sys.argv[1:]]
    trozos = [partir(f) for f in archivos]
    total_bits = 0.0
    total_bytes = 0
    for a in range(len(archivos)):
        for p in range(10):
            parte = trozos[a][p]
            mejor = 9.0
            for b in range(len(archivos)):
                if b == a:
                    continue
                ref = trozos[b][p]
                m = min(len(parte), len(ref))
                for seed in SEEDS:
                    r = transformar(ref, seed)[:m]
                    for opuesto in (False, True):
                        base = (255 - r) if opuesto else r
                        difs = ((parte[:m].astype(np.int16)
                                 - base.astype(np.int16)) % 256
                                ).astype(np.uint8)
                        costo = entropia(difs)
                        if costo < mejor:
                            mejor = costo
            total_bits += mejor * len(parte)
            total_bytes += len(parte)
    print(f"03 + seed shift/rotate referencia: "
          f"{total_bits / total_bytes:.3f} bits/byte")
    print("03 puro, sin seed: 6.547 bits/byte")


if __name__ == "__main__":
    main()
