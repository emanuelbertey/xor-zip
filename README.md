# xor-zip

Compresion por diferencias estilo Huffman, con busqueda de la
mejor referencia y transformacion por parte. Idea de Emanuel
(2026-12-31), comparada contra los metodos comunes.

## La idea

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

## Metodos, cada uno en su carpeta

| carpeta | metodo | medido en tests/png |
|---|---|---:|
| metodos/01_huffman_comun | frecuencia de bytes, sin referencia | 7,844 bits/byte |
| metodos/02_diferencia_una_referencia | diferencia contra el primer archivo | 7,417 directo / 7,905 opuesto |
| metodos/03_diferencia_por_partes | **busqueda por partes (Emanuel)** | **6,547 bits/byte** |
| metodos/04_zstd_por_archivo | zstd -19 cada archivo solo | 8.017.637 B |
| metodos/05_zstd_solido | mezcla solida + zstd -19 | 7.355.038 B |
| metodos/06_xz_solido | mezcla solida + xz afinado | 7.279.414 B |
| metodos/07_diccionario_zstd | diccionario entrenado | pierde en PNG, gana en codigo |
| metodos/08_hibrido_match | **por parte: diferencia si hay match, zstd normal, xz si es muy diferente** | **6.900.709 B** |
| metodos/09_seed_shift_rotate | seed shift/rotate sobre el 03 | 6,547, igual que el 03 |
| metodos/10_xor_hijo | hijo = A xor B, xz contra cada padre | pierde contra A+B directo |

Cada carpeta tiene su README con la explicacion y su script.

## Datos de prueba

tests/png/: los 10 PNG de las mediciones (8.696.439 B).
Ya vienen comprimidos por dentro, por eso los numeros son
duros; en datos crudos parecidos la diferencia 0 domina y
el costo tiende a ~1 bit/byte.
