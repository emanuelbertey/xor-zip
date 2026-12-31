#!/bin/sh
# zstd -19 por archivo, suma tamanos.
total=0
for f in "$@"; do
  n=$(zstd -19 -c "$f" 2>/dev/null | wc -c)
  echo "$f $n"
  total=$((total + n))
done
echo "total $total"
