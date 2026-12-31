# 08 Hibrido con match (Emanuel)

La idea por partes no calculaba si hay match. Este metodo
prueba por cada parte tres caminos y se queda con el mas
chico:

1. Diferencia estilo Huffman contra la mejor referencia
   (directo u opuesto), si hay match parecido.
2. Compresion normal zstd -19 de la parte.
3. xz afinado de la parte, si es muy diferente a todo.

Medido en los 10 PNG, 10 partes por archivo:

- total hibrido: **6.900.709 B**
- partes ganadas: diferencia 46, xz 51, zstd 3
- contra xz solido 7.279.414 B y zstd solido 7.355.038 B

Ojo: el costo de la diferencia es la entropia de los valores
(estilo Huffman ideal), no un codificador Huffman real
todavia; y las referencias son partes de otros archivos que
tambien hay que guardar, cada una por su mejor camino.

Uso: python3 hibrido.py ../../tests/png/*.png --partes 10
