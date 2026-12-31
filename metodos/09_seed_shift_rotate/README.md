# 09 Seed shift + rotate sobre el xz de Emanuel

xz es el metodo de Emanuel (el 03): diferencia por valor
contra una referencia, codificada estilo Huffman. No LZMA.

El 09 es ese algoritmo con seed: cada archivo en 10 partes,
cada parte pasea por todas las referencias, y antes de
comparar la referencia se transforma con una seed: shift
circular + rotacion de bits. Se prueban seeds 0-19, seed 0
es el xz puro. Script: seed_sobre_03.py.

Medido en los 10 PNG: **6,547 bits/byte**, igual que el xz
puro. Las seeds no ganaron: las partes ya estan alineadas
en la misma posicion, y shiftear/rotar la referencia rompe
esa alineacion.

Uso: python3 seed_sobre_03.py ../../tests/png/*.png
