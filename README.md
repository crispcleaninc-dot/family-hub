# Community Covenant side series (source)
The Unseen War (war_eps*.py), Auntie Bisi vs. the Devil + The Broken Hedge (ser_eps*.py), one episode per series per Cover to Cover day (Day N = Dec 19 2026 + (N-28) days).
- New week: write war_epsN.py / ser_epsN.py (same pattern), add imports to render_war.py, render_ser.py, mk_ser.py, mk_war.py (MODS), meta.py.
- Generate: in a family-hub clone, `python3 mk_ser.py <branch> com..,hed..` / `python3 mk_war.py <branch> uw..`, commit ep/ + .github, push branch.
- Render: pull.py <eps> -> /tmp/uwo, dewm.py <eps> (crop pollinations fallbacks), render_war.py <ep> --nopull (LG=en|fr|es), loop_ser.sh <eps>.
- Rules: KJV/Darby/RV verses (bib.py, kv.py), her F5 voice in English, no "Amen" (use Received), no AI text on screen, no modern objects in Bible shots.
- Bible data: copy data/kjv.json to /tmp/kjv.json and data/FreJND.json, data/SpaRV.json to /tmp/bib/ before running.
- Week 6+ (Day 64 on, ep 36+): readings follow the app's 365-day plan (community-covenant app/covertocover.js). Free upgrades: refs/<character>.webp = one reference picture per character; mk_*.py put it in shots.json and the workflow draws those shots with FLUX.1 Kontext from the picture (gen/img6.py; new characters get a picture first via gen/refgen.py, branch b2-<branch>-refs). Every Short shot also gets i2v motion. Renders use intro.py (animated intro, landscape for the Unseen War), big 1-3 word center captions (Bebas Neue, fonts/), one warm grade for every shot, white light flash on armored-angel shots.
- Music: render scripts read /tmp/mmus/cs1..6.wav. If her chosen beat isn't on the machine, `python3 snd/pads.py` makes six original pad beds there.
- Week 7 (Days 71-77, ep 43-49): war_eps7.py (Season 7, Dre), ser_eps7.py (Bisi 43-49, Broken Hedge S7, Kelechi). Devil has his new look (no tail).
- bib.py maps Darby's Hebrew numbering for Deuteronomy 23 and 29.
