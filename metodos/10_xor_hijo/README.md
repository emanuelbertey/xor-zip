# 10 Bloque hijo XOR

Dos bloques padre A y B, chicos (16 KB). El hijo es A xor B.
Se comprime xz del hijo contra cada padre (padre+hijo en un
flujo), se mira cuanto suma el hijo sobre cada padre y se
queda el padre de mejor ganancia. Comparacion: A+B directo.

Medido en los PNG, bloque posicion 10 de cada archivo:

| padres | xz hijo solo | hijo suma sobre A | hijo suma sobre B | mejor padre+hijo | A+B directo |
|---|---:|---:|---:|---:|---:|
| 0-1 | 16.444 | 16.712 | 16.556 | 32.176 | 31.480 |
| 0-2 | 16.444 | 16.688 | 16.664 | 32.152 | 30.792 |
| 1-2 | 16.444 | 16.556 | 16.688 | 32.560 | 31.808 |
| 3-4 | 16.444 | 16.708 | 16.692 | 32.172 | 30.716 |
| 5-6 | 16.444 | 16.700 | 16.384 | 32.588 | 32.520 |

Info: el hijo XOR de bloques PNG ya comprimidos sale
incomprimible, 16.444 B para un bloque de 16.384 B, y
padre+hijo siempre pierde contra guardar A+B directo.
El XOR destruye la estructura que xz aprovecha. El hijo
solo ganaria si los padres fueran muy parecidos, ahi el
XOR seria casi todo ceros.

Uso: python3 xor_hijo.py ../../tests/png/*.png
