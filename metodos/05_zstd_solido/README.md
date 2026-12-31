# 05 zstd solido

Que hace: mezcla todos los archivos parecidos en un solo
flujo y comprime ese flujo con zstd -19. Asi encuentra
repeticiones entre archivos, no solo adentro de cada uno.

Medido en los 10 PNG: 7.355.038 B (6,766 bits/byte).

Uso: ./zstd_solido.sh ../../tests/png/*.png
