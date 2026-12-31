# 07 Diccionario zstd

Que hace: entrena un diccionario con archivos parecidos y
comprime cada archivo contra ese diccionario. Gana en
archivos chicos parecidos (codigo, logs, JSON): medido
16% en codigo C. En los PNG perdio: 8.056.075 B contra
8.017.637 B sin diccionario, porque el PNG ya viene
comprimido por dentro.

Uso: entrenar con una parte, probar con la otra:
  zstd --train train/*.png -o dict.bin --maxdict=16384
  zstd -19 -D dict.bin archivo.png
