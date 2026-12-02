# Rebuilds the series section of the review page from the folders here (Nov 28 2026).
import os, re
H = os.path.dirname(os.path.abspath(__file__))
S = [('windows-of-grace', 'Windows of Grace', "From Joel Osteen's message “Windows of Grace.” Each ends by pointing to his full message on his own channel."),
     ('power-of-the-tongue', 'Power of the Tongue', "From Joel Osteen's message “Say So.” Proverbs 6:2 and 18:21. Each ends by pointing to his full message on his own channel."),
     ('fresh-anointing', 'A Fresh Anointing', "From Joel Osteen's message “A Fresh Anointing.” Each ends by pointing to his full message on his own channel."),
     ('comfortable-sins', 'Comfortable Sins', "Inspired by a reel from Hardly Initiated: why we excuse horoscopes, psychics and mediums while preaching hard against other sins. Ends with grace. Each ends by pointing to the original reel.")]
out = ''
for d, t, n in S:
    p = os.path.join(H, d)
    if not os.path.isdir(p):
        out += '<h2>%s</h2><p class="note">Full-motion version (real moving people in every shot, your voice) is being made now. It will appear here when ready.</p>' % t; continue
    vs = sorted([f for f in os.listdir(p) if f.endswith('.mp4')], key=lambda f: int(re.findall(r'(\d+)\.mp4', f)[0]))
    if not vs: continue
    out += '<h2>%s: Faith &amp; Findings / YouTube Shorts (%d videos, real moving people, your voice)</h2><p class="note">%s</p><div class="grid">' % (t, len(vs), n)
    for f in vs:
        k = re.findall(r'(\d+)\.mp4', f)[0]
        out += '<div class="v"><b>Part %s</b><video controls preload="metadata" src="%s/%s"></video></div>' % (k, d, f)
    out += '</div>'
idx = os.path.join(H, 'index.html'); s = open(idx).read()
s = re.sub(r'<div id="series">.*?</div><!--/series-->|<div id="series"></div>', '<div id="series">' + out + '</div><!--/series-->', s, flags=re.S)
open(idx, 'w').write(s); print('ok', len(out))
