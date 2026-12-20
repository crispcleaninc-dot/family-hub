# Community Covenant side series (source)
The Unseen War (war_eps*.py), Auntie Bisi vs. the Devil + The Broken Hedge (ser_eps*.py), one episode per series per Cover to Cover day (Day N = Dec 19 2026 + (N-28) days).
- New week: write war_epsN.py / ser_epsN.py (same pattern), add imports to render_war.py, render_ser.py, mk_ser.py, mk_war.py (MODS), meta.py.
- Generate: in a family-hub clone, `python3 mk_ser.py <branch> com..,hed..` / `python3 mk_war.py <branch> uw..`, commit ep/ + .github, push branch.
- Render: pull.py <eps> -> /tmp/uwo, dewm.py <eps> (crop pollinations fallbacks), render_war.py <ep> --nopull (LG=en|fr|es), loop_ser.sh <eps>.
- Rules: KJV/Darby/RV verses (bib.py, kv.py), her F5 voice in English, no "Amen" (use Received), no AI text on screen, no modern objects in Bible shots.
- Bible data: copy data/kjv.json to /tmp/kjv.json and data/FreJND.json, data/SpaRV.json to /tmp/bib/ before running.
