#!/usr/bin/env python3
"""Huffman comun: costo por frecuencia de bytes, sin referencia."""
import collections, math, sys

datos = b"".join(open(r, "rb").read() for r in sys.argv[1:])
conteo = collections.Counter(datos)
n = len(datos)
bits = -sum((v / n) * math.log2(v / n) for v in conteo.values())
print(f"bytes: {n}")
print(f"huffman comun: {bits:.3f} bits/byte (sin comprimir: 8.000)")
