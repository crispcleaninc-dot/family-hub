# Dec 22 2026, her direction: once a whole series is out, put every part together as ONE complete movie and stream it
# in the morning lives: Wisdom Reels first, then the series movies with our other short stories and films, a little
# music at the end. Only series whose every part is aired AND saved on family-hub are listed here.
# A ref with "+" joins split parts of one file (part00+part01) before playing.
# Not listed yet (some parts were never saved to GitHub): Sons of God, The Family Line, Stars and the Scriptures,
# The Feasts of the Lord, Power of the Tongue, Windows of Grace.

MOVIES = [
 dict(series='God Sends a Deliverer', air='2026-12-18', parts=[
   ('Othniel', 'v2-videos:v/out_othniel.mp4'),
   ('Deborah', 'v2-videos:v/out_deborah.mp4'),
   ('Moses', 'vids-b3:v/Moses_Deliverer_Ep3.mp4'),
   ('Esther · For Such a Time as This', 'esther-out:Esther_Deliverer_Ep4.mp4'),
   ('Jesus the Deliverer', 'prod-out4:out_jesusdeliverer.mp4'),
   ('The Comforter', 'prod-out5:comforter.mp4')]),
 dict(series='To God Be the Glory', air='2026-12-19', parts=[
   ('Gideon · 300 Against an Army', 'v2-videos:v/out_gideon_motion.mp4'),
   ('David and Goliath', 'v2-videos:v/out_david.mp4'),
   ('Rahab', 'vids-b3:v/Rahab_Glory_Ep3.mp4'),
   ('The Singers Went First', 'prod-out3:out_singers.mp4'),
   ('The Boy With Five Loaves', 'prod-out5:loaves.mp4'),
   ('Mary Magdalene', 'prod-out5:magdalene.mp4')]),
 dict(series='The Left-Handed', air='2026-12-07', parts=[
   ('Ehud', 'v2-videos:v/out_ehud.mp4'),
   ("The Archers Who Joined David", 'v2-videos:v/out_archers.mp4'),
   ('The 700 Slingers', 'v2-videos:v/out_slingers.mp4')]),
 dict(series='Sharp Tongues', air='2026-12-17', parts=[('Episode %d' % i, 'v2-videos:v/Sharp_Ep%d.mp4' % i) for i in range(1, 8)]),
 dict(series='Betrayed by a Church Sister', air='2026-11-24', parts=[
   ('Betrayed by a Church Sister', 'en2-videos:out/africa_en.mp4'),
   ('Why Auntie Odile Ran', 'afr2-films:g1_en.mp4'),
   ('One Year After the Betrayal', 'afr2-films:g2_en.mp4'),
   ('She Betrayed Me… Now She Wants Back In', 'afr2-films:g3_en.mp4')]),
 dict(series='Hebrew Word Study', air='2026-12-21', parts=[(w, r) for w, r in [
   ('Bara', 'v2-videos:v/HW1_Bara.mp4'), ('Tohu va-Bohu', 'v2-videos:v/HW2_TohuVaBohu.mp4'), ('Ruach', 'v2-videos:v/HW3_Ruach.mp4'),
   ('Adam', 'v2-videos:v/HW4_Adam.mp4'), ('Ot', 'v2-videos:v/HW5_Ot.mp4'), ('Tav', 'v2-videos:v/HW6_Tav_v2.mp4'),
   ('Or', 'v2-videos:v/HW7_Or.mp4'), ('Tov', 'v2-videos:v/HW8_Tov.mp4'), ('Tselem', 'v2-videos:v/HW9_Tselem.mp4'),
   ('Nephesh', 'v2-videos:v/HW10_Nephesh.mp4'), ('Ezer', 'v2-videos:v/HW11_Ezer.mp4'), ('Berit', 'v2-videos:v/HW12_Berit.mp4'),
   ('Chesed', 'v2-videos:v/HW13_Chesed.mp4'), ('Emunah', 'prod-out2:out_hw14.mp4'), ('Shalom', 'prod-out:out_hw15.mp4'),
   ('Shema', 'prod-out:out_hw16.mp4'), ('Qadosh', 'prod-out2:out_hw17.mp4'), ('Yeshuah', 'prod-out:out_hw18.mp4'),
   ('Kavod', 'prod-out2:out_hw19.mp4'), ('Tikvah', 'prod-out:out_hw20.mp4')]]),
]

# Our other short stories and films (English, already public on Community Covenant). Private ones are left out
# (The Table, Nobody Asked What Happened); grown-ups-only film 13 is left out of morning lives.
FILMS = [
 dict(series='Community Covenant Films', title='Many Fathers', ref='cc4-films-v2:out/f1_en.mp4'),
 dict(series='Community Covenant Films', title='The Sealed Prayers', ref='cc4-films-v2:out/f2_en.mp4'),
 dict(series='Community Covenant Films', title='My Brother Told Me', ref='cc4-films-v2:out/f3_en.mp4'),
 dict(series='Community Covenant Films', title='Walking With Grandma', ref='cc4-films-v2:out/f4_en.mp4'),
 dict(series='Community Covenant Films', title='"God Bless" Isn\'t an Apology', ref='cc7-films:o13/f14_en.mp4'),
 dict(series='Community Covenant Films', title='The Result Came Back Bad', ref='en2-videos:out/india_en.mp4'),
 dict(series='Community Covenant Films', title='She Called Me a Witch', ref='v2-videos:v/out_ci_en.mp4'),
 dict(series='Community Covenant Films', title='Neema', ref='v2-videos:v/out_neema_en.mp4'),
 dict(series='Bible Movie', title='As Ye Have Spoken: The Power of the Tongue', ref='stream-spoken:part00+part01'),
 dict(series='Bible Movie', title='Women of the Judges: The Palm Tree and the Tent Peg · Whither Thou Goest', ref='stream-women:wj_00+wj_01+wj_02+wj_03+wj_04'),
 dict(series='Apocrypha Friday', title='Tobit: Two Prayers Answered the Same Day', ref='v2-videos:v/out_tobit.mp4'),
 dict(series='Apocrypha Friday', title='1 Esdras: Great Is Truth', ref='v2-videos:v/Esdras_GreatIsTruth.mp4'),
 dict(series='Apocrypha Friday', title='Judith', ref='prod-out2:out_judith.mp4'),
]
