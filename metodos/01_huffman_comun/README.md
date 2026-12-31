# 01 Huffman comun

Que hace: cuenta que bytes se repiten en el archivo y cobra
pocos bits por los comunes, mas bits por los raros. No mira
posiciones ni referencias.

Medido en los 10 PNG de tests/png: 7,844 bits/byte.

Uso: python3 huffman_comun.py ../../tests/png/*.png
