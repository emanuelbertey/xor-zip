#!/usr/bin/env python3
"""Hibrido por parte (Emanuel, 2026-12-31):

Para cada parte se prueban tres caminos y gana el mas chico:
1. diferencia estilo Huffman contra la mejor referencia
   (directo u opuesto), si hay match parecido;
2. compresion normal zstd -19 de la parte;
3. xz afinado de la parte, si es muy diferente a todo.

El costo de la diferencia es la entropia de los valores de
diferencia (estilo Huffman) mas unos bits para decir que
referencia y modo se uso.
"""

import collections
import math
import subprocess
import sys


def entropia(diferencias):
    n = len(diferencias)
    conteo = collections.Counter(diferencias)
    return -sum((v / n) * math.log2(v / n) for v in conteo.values())


def costo_diferencia(parte, candidatas):
    mejor = None
    for idx, ref in enumerate(candidatas):
        if ref is None:
            continue
        m = min(len(parte), len(ref))
        if m == 0:
            continue
        for opuesto in (False, True):
            if opuesto:
                difs = [(parte[i] - (255 - ref[i])) % 256 for i in range(m)]
            else:
                difs = [(parte[i] - ref[i]) % 256 for i in range(m)]
            # Bytes de la parte que la referencia no cubre: crudos.
            costo = entropia(difs) * m / 8 + (len(parte) - m)
            costo += 2  # decir referencia y modo
            if mejor is None or costo < mejor[0]:
                mejor = (costo, idx, opuesto)
    return mejor


def costo_zstd(parte):
    out = subprocess.run(["zstd", "-19", "-c"], input=parte,
                         capture_output=True).stdout
    return len(out)


def costo_xz(parte):
    out = subprocess.run(
        ["xz", "-c", "--format=xz", "--lzma2=dict=64MiB,lc=4,pb=0"],
        input=parte, capture_output=True).stdout
    return len(out)


def partir(datos, partes):
    tam = (len(datos) + partes - 1) // partes
    return [datos[i * tam:(i + 1) * tam] for i in range(partes)]


def main():
    args = sys.argv[1:]
    partes = 10
    if "--partes" in args:
        i = args.index("--partes")
        partes = int(args[i + 1])
        del args[i:i + 2]
    archivos = [(r, open(r, "rb").read()) for r in args]
    trozos = [partir(d, partes) for _, d in archivos]

    print("| archivo | parte | gana | bytes | diferencia | zstd | xz |")
    print("|---|---:|---|---:|---:|---:|---:|")
    total = 0.0
    cuenta = collections.Counter()
    for a, (ruta, _) in enumerate(archivos):
        for p in range(partes):
            parte = trozos[a][p]
            if not parte:
                continue
            candidatas = [trozos[b][p] if b != a else None
                          for b in range(len(archivos))]
            dif = costo_diferencia(parte, candidatas)
            opciones = {
                "diferencia": dif[0] if dif else float("inf"),
                "zstd": costo_zstd(parte),
                "xz": costo_xz(parte),
            }
            gana = min(opciones, key=opciones.get)
            cuenta[gana] += 1
            total += opciones[gana]
            nombre = ruta.rsplit("/", 1)[-1]
            print(f"| {nombre} | {p} | {gana} | {opciones[gana]:.0f} "
                  f"| {opciones['diferencia']:.0f} | {opciones['zstd']} "
                  f"| {opciones['xz']} |")
    print()
    print(f"total hibrido: {total:.0f} B")
    print(f"partes ganadas: {dict(cuenta)}")


if __name__ == "__main__":
    main()
