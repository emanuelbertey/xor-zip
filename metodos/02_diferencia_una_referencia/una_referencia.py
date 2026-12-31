#!/usr/bin/env python3
"""Diferencia contra una sola referencia, directo y opuesto."""
import collections, math, sys

archivos = [open(r, "rb").read() for r in sys.argv[1:]]
ref = archivos[0]
for nombre, opuesto in (("directo", False), ("opuesto", True)):
    conteo = collections.Counter()
    n = 0
    for f in archivos[1:]:
        m = min(len(f), len(ref))
        for i in range(m):
            base = (255 - ref[i]) if opuesto else ref[i]
            conteo[(f[i] - base) % 256] += 1
        n += m
    bits = -sum((v / n) * math.log2(v / n) for v in conteo.values())
    print(f"{nombre}: {bits:.3f} bits/byte, diferencia 0: {100*conteo[0]/n:.1f}%")
