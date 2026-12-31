#!/bin/sh
# Todos juntos en un flujo, xz LZMA2 afinado.
cat "$@" | xz -c --format=xz --lzma2=dict=64MiB,lc=4,pb=0 | wc -c
