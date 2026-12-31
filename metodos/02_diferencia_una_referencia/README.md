# 02 Diferencia, una referencia

Que hace: el primer archivo es la referencia. De los demas se
saca la diferencia byte a byte en la misma posicion (sin XOR:
valor 0 si es igual, +3, -5...) y esas diferencias se cobran
estilo Huffman: la comun pocos bits, las raras mas.
Modo opuesto: compara contra la referencia invertida.

Medido en los 10 PNG: directo 7,417 bits/byte (diferencia 0
en 14,8% de los bytes), opuesto 7,905 (0,3%).

Uso: python3 una_referencia.py ../../tests/png/*.png
