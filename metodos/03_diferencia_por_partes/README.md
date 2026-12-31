# 03 Diferencia por partes (metodo de Emanuel)

Que hace: parte cada archivo en N partes. Cada parte pasea
por todas las referencias (la misma parte de los demas
archivos) y prueba directo y opuesto. Gana la combinacion
cuyas diferencias quedan mas concentradas en valores comunes
(triangulacion), cobradas estilo Huffman.

Medido en los 10 PNG, 10 partes: 6,547 bits/byte.
Le gana a Huffman comun (7,844), zstd por archivo (7,376)
y zstd solido (6,766).

Uso: python3 test_diferencias.py ../../tests/png/*.png --partes 10
