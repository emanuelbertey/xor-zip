#!/usr/bin/env python3
"""xor-zip: prueba de diferencias estilo Huffman.

Idea (Emanuel, 2026-12-31):
- No XOR. Se mira el byte contra una referencia y se saca la
  diferencia como valor: 0 si es igual, +3, -5, etc.
- Las diferencias se codifican estilo Huffman: la mas comun
  cuesta pocos bits, las raras mas bits. El costo promedio es
  la entropia de la distribucion de diferencias.
- No se toma una sola referencia: se pasea por todas.
- Cada archivo se parte en N partes y se itera parte por parte:
  cada parte elige su mejor referencia y transformacion
  (directo u opuesto) entre las partes equivalentes de los
  demas archivos.

Uso:
    python3 test_diferencias.py archivo1 archivo2 ... [--partes 10]
"""

import collections
import math
import sys


def entropia_bits_por_byte(diferencias):
    """Costo promedio estilo Huffman de una lista de diferencias."""
    n = len(diferencias)
    if n == 0:
        return 0.0
    conteo = collections.Counter(diferencias)
    return -sum((v / n) * math.log2(v / n) for v in conteo.values())


def diferencias(dato, referencia, opuesto=False):
    """Diferencia byte a byte, en la misma posicion.

    opuesto=True compara contra la referencia invertida
    (255 - byte): anti-parecido.
    """
    m = min(len(dato), len(referencia))
    if opuesto:
        return [(dato[i] - (255 - referencia[i])) % 256 for i in range(m)]
    return [(dato[i] - referencia[i]) % 256 for i in range(m)]


def partir(datos, partes):
    """Parte un archivo en `partes` trozos de tamano parecido."""
    tam = (len(datos) + partes - 1) // partes
    return [datos[i * tam:(i + 1) * tam] for i in range(partes)]


def mejor_para_parte(parte, candidatas):
    """Prueba todas las referencias x transformaciones.

    Devuelve (bits_por_byte, indice_referencia, opuesto).
    """
    mejor = None
    for idx, ref in enumerate(candidatas):
        if ref is None:
            continue
        for opuesto in (False, True):
            difs = diferencias(parte, ref, opuesto)
            if not difs:
                continue
            costo = entropia_bits_por_byte(difs)
            if mejor is None or costo < mejor[0]:
                mejor = (costo, idx, opuesto)
    return mejor


def main():
    args = sys.argv[1:]
    partes = 10
    if "--partes" in args:
        i = args.index("--partes")
        partes = int(args[i + 1])
        del args[i:i + 2]
    if len(args) < 2:
        print(__doc__)
        return 1

    archivos = []
    for ruta in args:
        with open(ruta, "rb") as f:
            archivos.append((ruta, f.read()))

    # Cada archivo partido en `partes` trozos.
    trozos = [partir(datos, partes) for _, datos in archivos]

    print(f"archivos: {len(archivos)}  partes por archivo: {partes}")
    print()
    print("| archivo | parte | mejor ref | modo | bits/byte |")
    print("|---|---:|---:|---|---:|")

    total_bytes = 0
    total_bits = 0.0
    for a, (ruta, datos) in enumerate(archivos):
        for p in range(partes):
            parte = trozos[a][p]
            if not parte:
                continue
            # Candidatas: la misma parte de todos los demas.
            candidatas = [
                trozos[b][p] if b != a else None
                for b in range(len(archivos))
            ]
            mejor = mejor_para_parte(parte, candidatas)
            if mejor is None:
                continue
            costo, ref_idx, opuesto = mejor
            nombre = ruta.rsplit("/", 1)[-1]
            modo = "opuesto" if opuesto else "directo"
            print(f"| {nombre} | {p} | {ref_idx} | {modo} | {costo:.3f} |")
            total_bytes += len(parte)
            total_bits += costo * len(parte)

    print()
    if total_bytes:
        print(f"promedio ponderado: {total_bits / total_bytes:.3f} bits/byte "
              f"(sin comprimir: 8.000)")
        print(f"bytes probados: {total_bytes}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
