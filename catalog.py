# Videos already finished on family-hub branches, with the date each one goes public (ET). Recap uses only aired ones.
import datetime as dt
D = dt.date
C = []
def add(air, series, title, ref): C.append(dict(air=str(air), series=series, title=title, ref=ref))
for n in range(1, 15):
    p = 'cc-redo:Day%02d_Reading_Drama%s.mp4' % (n, '_v2' if n == 1 else '')
    if n == 14: p = 'fnfd2-vid-14:out/Day14_Reading_Drama.mp4'
    add(D(2026, 11, 21) + dt.timedelta(n), 'Cover to Cover', 'Day %d' % n, p)
for n in range(15, 22):
    add(D(2026, 12, 6) if n == 15 else D(2026, 12, n - 9), 'Cover to Cover', 'Day %d' % n, 'vids-b3:v/CtC_Day%d.mp4' % n)
HW = ['Bara', 'TohuVaBohu', 'Ruach', 'Adam', 'Ot', 'Tav_v2', 'Or', 'Tov', 'Tselem', 'Nephesh', 'Ezer', 'Berit', 'Chesed']
for i, w in enumerate(HW, 1):
    add(D(2026, 11, 28) + dt.timedelta(i), 'Hebrew Word Study', w.replace('_v2', '').replace('TohuVaBohu', 'Tohu va-Bohu'),
        'v2-videos:v/HW%d_%s.mp4' % (i, w.replace('Tav_v2', 'Tav_v2') if i != 6 else 'Tav_v2'))
for i, d in enumerate([D(2026,11,29), D(2026,11,29), D(2026,12,3), D(2026,12,6), D(2026,12,10), D(2026,12,13), D(2026,12,17)], 1):
    add(d, 'Sharp Tongues', 'Episode %d' % i, 'v2-videos:v/Sharp_Ep%d.mp4' % i)
add(D(2026,11,30), 'The Left-Handed', 'The Archers', 'v2-videos:v/out_archers.mp4')
add(D(2026,12,1), 'The Feasts of the Lord', 'Part 1 · God Has a Calendar', 'v2-videos:v/Feasts_P1.mp4')
add(D(2026,12,2), 'The Family Line', "Part 2 · Japheth's Children", 'v2-videos:v/FamilyLine_P2.mp4')
add(D(2026,12,4), 'Apocrypha Friday', 'Great Is Truth', 'v2-videos:v/Esdras_GreatIsTruth.mp4')
add(D(2026,12,5), 'Power of the Tongue', 'Part 1', 'v2-videos:v/PoT_Part1_fixed.mp4')
add(D(2026,12,8), 'The Feasts of the Lord', 'Part 2', 'v2-videos:v/Feasts_P2.mp4')
add(D(2026,12,9), 'The Family Line', 'Part 3', 'v2-videos:v/FamilyLine_P3.mp4')
add(D(2026,12,9), 'God Sends a Deliverer', 'Moses', 'vids-b3:v/Moses_Deliverer_Ep3.mp4')
add(D(2026,12,11), 'To God Be the Glory', 'Rahab', 'vids-b3:v/Rahab_Glory_Ep3.mp4')
add(D(2026,12,13), 'God Sends a Deliverer', 'Esther', 'esther-out:Esther_Deliverer_Ep4.mp4')
C.sort(key=lambda c: c['air'])
# The day's snippet: that day's English Cover to Cover Short (+ Hebrew word of the day when it exists)
def snippets(day):
    out = []
    n = (day - D(2026, 12, 6)).days + 15 if day >= D(2026, 12, 7) else None
    if n and n <= 21: out.append(dict(series='Cover to Cover', title='Today · Day %d' % n, ref='vids-b3:s/Short_en_Day%d.mp4' % n))
    return out
