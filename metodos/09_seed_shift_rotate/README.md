# 09 Seed shift + rotate sobre el algoritmo del 03

Lo correcto (Emanuel): el test 09 es el algoritmo del 03
con seed. Cada archivo en 10 partes, cada parte pasea por
todas las referencias, y antes de comparar la referencia se
transforma con una seed: shift circular + rotacion de bits.
Se prueban seeds 0-19, seed 0 es el 03 puro.
Script: seed_sobre_03.py.

Medido en los 10 PNG: **6,547 bits/byte**, igual que el 03
puro. Las seeds no ganaron: las partes ya estan alineadas
en la misma posicion, y shiftear/rotar la referencia rompe
esa alineacion. La seed ayudaria si los datos vinieran
desplazados o rotados de origen.

## Pruebas anteriores, sobre xz (no era esto)

La seed es un numero de entrada. Genera por bloque de
64 KB un shift circular de bytes y una rotacion de bits.
Se transforma todo, se comprime con xz afinado, y para
recuperar se invierte con la misma seed.

Medido en los 10 PNG mezclados:

| seed | xz |
|---|---:|
| sin seed | 7.279.476 B |
| 1 | 7.907.120 B |
| 2 | 8.005.244 B |
| 3 | 8.048.696 B |
| 42 | 8.011.916 B |
| 1234 | 7.943.460 B |

Resultado: shift/rotate al azar empeora xz, porque rompe
los patrones que xz aprovecha. La transformacion solo
ayuda si se elige buscando match, como en el metodo 03/08,
no al azar con seed.

Uso: python3 seed_shift_rotate.py ../../tests/png/*.png

## Por parte, no solido

Correccion de Emanuel: partir cada PNG en 10 como en el
metodo 03 y meter seed sobre cada parte, probando seeds
0-4 y quedandose con la mejor por parte (seed 0 = sin
transformar). Script: seed_por_parte.py.

Medido: xz por parte sin seed 8.077.952 B; mejor seed por
parte 8.077.456 B. Gana solo 496 B: la seed 0 gano en 97
de 100 partes. Shift/rotate de la parte sola, sin referencia
contra la que matchear, casi nunca ayuda a xz.
