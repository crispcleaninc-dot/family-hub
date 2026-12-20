#!/bin/bash
# render queue: rq.sh ep:lang[:nomot1,nomot2] ...   (uw* -> render_war.py, others -> render_ser.py)
cd /home/claude/war
for it in "$@"; do
  IFS=: read e l nm <<< "$it"; ex=""; [ -n "$nm" ] && ex="--nomot $nm"
  if [[ $e == uw* ]]; then o=out_${e}$([ $l != en ] && echo _$l).mp4; s=render_war.py; else o=out_${e}_${l}.mp4; s=render_ser.py; fi
  [ -f $o ] && continue
  LG=$l timeout 2400 python3 $s $e --nopull $ex > /tmp/rs_${e}_${l}.log 2>&1 && echo "OK $e $l" || echo "FAIL $e $l $(tail -2 /tmp/rs_${e}_${l}.log | tr '\n' ' ' | cut -c1-200)"
done
