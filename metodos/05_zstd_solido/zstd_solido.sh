#!/bin/sh
# Todos juntos en un flujo, zstd -19.
cat "$@" | zstd -19 -c 2>/dev/null | wc -c
