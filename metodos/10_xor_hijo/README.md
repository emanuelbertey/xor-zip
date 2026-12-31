# 10 Bloque hijo XOR, con el xz de Emanuel

xz es el metodo de Emanuel (el 03): diferencia por valor
contra una referencia, codificada estilo Huffman. No LZMA.
Cuando Emanuel dice xz, es su metodo.

Dos bloques padre A y B de 16.384 B, en padres/padre_a.bin
y padres/padre_b.bin. El hijo es A xor B. Se comprime el
hijo contra cada padre con el xz de Emanuel y gana el
padre de menor costo. Con un padre y el hijo se recupera
el otro padre por xor.

Medido:

| que | bits/byte | bytes |
|---|---:|---:|
| padre A contra padre B | 7,987 | - |
| hijo contra padre A | 7,932 | 16.245 |
| hijo contra padre B | 7,914 | 16.208 |
| A + hijo, total guardado | - | 32.030 |
| B + hijo, total guardado | - | 32.281 |
| dos padres con el 03, partes | 7,880 | 32.276 |
| dos padres juntos LZMA, comparacion | - | 31.480 |

En este bloque el hijo gana contra padre contra padre,
pero pierde contra LZMA juntos. Rotar un padre antes del
xor no baja el hijo. Ruido de seed sobre valores no cambia
Huffman: permuta simbolos, mismas frecuencias.

Uso: python3 xor_hijo.py ../../tests/png/*.png
