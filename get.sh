#!/bin/bash
# fetch this shard's motion clips from the fl-<i>_<k> branches
K=${SHARD%/*}; N=${SHARD#*/}; mkdir -p img
for i in $(seq 0 265); do [ $((i % N)) -eq $K ] || continue
  for k in 0 1 2; do
    git fetch -q --depth=1 origin fl-${i}_$k 2>/dev/null || continue
    git show FETCH_HEAD:out/${i}_$k.mp4 > img/${i}_v$k.mp4 2>/dev/null || rm -f img/${i}_v$k.mp4
  done
done
ls img | wc -l
