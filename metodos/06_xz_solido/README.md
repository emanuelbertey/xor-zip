# 06 xz solido afinado

Que hace: mezcla solida igual que el metodo 05, pero con
xz/LZMA2 afinado (dict=64MiB, lc=4, pb=0). lc=4 es cuantos
bits del byte anterior usa el modelo; en datos tipo PNG
ayuda. Comprime mucho mas lento que zstd: sirve para
guardar/mover, no para servir en vivo.

Medido en los 10 PNG: 7.279.414 B, verificado ida y vuelta
con SHA-256, descomprime en 0,7 s.

Uso: ./xz_solido.sh ../../tests/png/*.png
