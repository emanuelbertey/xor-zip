# xor-zip

Compresion por diferencias estilo Huffman, con busqueda de la
mejor referencia y transformacion por parte.

Idea de Emanuel (2026-12-31):

- No XOR: se mira el byte contra una referencia y se saca la
  diferencia como valor (0 si es igual, +3, -5, ...).
- Las diferencias se codifican estilo Huffman: la mas comun
  cuesta pocos bits (la idea: 1 bit), las raras mas bits.
- No hay una sola referencia: se pasea por todas.
- Cada archivo se parte en N partes y se itera parte por parte;
  cada parte elige su mejor referencia y transformacion
  (directo u opuesto; a futuro rotacion y shift).
- Triangulacion: gana la combinacion que deja las diferencias
  mas concentradas en los valores comunes.

## Estructura

```
src/test_diferencias.py   el test
tests/png/                los 10 PNG de la prueba (8,7 MB)
```

## Prueba

```
python3 src/test_diferencias.py tests/png/*.png --partes 10
```

Para cada parte de cada archivo prueba todas las referencias
(la misma parte de los demas archivos) en modo directo y
opuesto, y reporta el costo promedio estilo Huffman
(entropia de las diferencias) de la mejor combinacion.

Medido 2026-12-31 con 10 PNG (8,7 MB, ya comprimidos por
dentro): referencia unica directa 7,42 bits/byte, opuesto
7,91. Buscando la mejor referencia por parte (10 partes,
directo/opuesto): **6,547 bits/byte** promedio ponderado.
En datos crudos parecidos, donde la diferencia 0 domina,
el costo tiende a ~1 bit/byte.
