#!/bin/bash
# pull any new motion clips / narration, keeping real files only
cd /home/claude/family-hub
for b in $(git ls-remote --heads origin "ss1-mot-*" | awk '{print $2}' | sed 's#refs/heads/##'); do
  s=${b#ss1-mot-}; [ -s /home/claude/ss1/mot/$s.mp4 ] && continue
  rm -rf /tmp/pm; mkdir -p /tmp/pm; git fetch -q --depth 1 origin $b && git archive FETCH_HEAD out | tar -x -C /tmp/pm --strip-components=1
  [ -s /tmp/pm/$s.mp4 ] && cp /tmp/pm/$s.mp4 /home/claude/ss1/mot/$s.mp4
  cp /tmp/pm/log_mot_$s.txt /home/claude/ss1/mot/ 2>/dev/null
done
for b in $(git ls-remote --heads origin "ss1-img-*" | awk '{print $2}' | sed 's#refs/heads/##'); do
  s=${b#ss1-img-}; [ -s /home/claude/ss1/img/$s.webp ] && continue
  git fetch -q --depth 1 origin $b && git archive FETCH_HEAD out | tar -x -C /home/claude/ss1/img --strip-components=1
done
if git ls-remote --exit-code --heads origin ss1-f5-en0 >/dev/null && [ ! -s /home/claude/ss1/f5/en_n18.wav ]; then
  git fetch -q --depth 1 origin ss1-f5-en0 && git archive FETCH_HEAD out | tar -x -C /home/claude/ss1/f5 --strip-components=1
fi
echo mot: $(ls /home/claude/ss1/mot/*.mp4 2>/dev/null | xargs -n1 basename | tr '\n' ' ')
echo img: $(ls /home/claude/ss1/img/*.webp | xargs -n1 basename | tr '\n' ' ')
echo f5: $(ls /home/claude/ss1/f5/*.wav 2>/dev/null | wc -l)
