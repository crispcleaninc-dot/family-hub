#!/bin/bash
# render every series ep/lang whose inputs are complete and not yet rendered
cd /home/claude/war
for e in "$@"; do for l in en fr es; do
  [ -f out_${e}_${l}.mp4 ] && continue
  LG=$l timeout 900 python3 render_ser.py $e --nopull > /tmp/rs_${e}_${l}.log 2>&1 && echo "OK $e $l" || echo "WAIT $e $l $(grep -o "missing.*" /tmp/rs_${e}_${l}.log | head -c 120)"
done; done
