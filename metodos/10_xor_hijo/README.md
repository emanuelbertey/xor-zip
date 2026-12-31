# 10 Bloque hijo XOR, con el xz de Emanuel

xz es el metodo de Emanuel (el 03): diferencia por valor
contra una referencia, codificada estilo Huffman. No LZMA.

Dos bloques padre A y B, chicos (16 KB). El hijo es A xor B.
Se comprime el hijo contra cada padre con el metodo de
Emanuel y gana el padre de menor costo. Tambien se prueba
rotar el padre B antes del xor.

Medido en un bloque de los PNG:

| variante | hijo contra A | hijo contra B | hijo contra B rotado |
|---|---:|---:|---:|
| sin rotar | 7,932 | 7,914 | - |
| B rotado mitad | 7,931 | 7,989 | 7,909 |
| B rotado cuarto | 7,930 | 7,989 | 7,911 |
| B rotado 1 byte | 7,932 | 7,988 | 7,908 |

Bits por byte. El hijo XOR cuesta casi 8: no baja, ni
rotando un padre. El xor entre bloques PNG ya comprimidos
no deja diferencia concentrada que Huffman pueda cobrar
barato.

Uso: python3 xor_hijo.py ../../tests/png/*.png
