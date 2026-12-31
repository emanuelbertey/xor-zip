# 04 zstd por archivo

Que hace: comprime cada archivo por separado con zstd -19.
No aprovecha parecido entre archivos.

Medido en los 10 PNG: 8.017.637 B (7,376 bits/byte).

Uso: ./zstd_por_archivo.sh ../../tests/png/*.png
