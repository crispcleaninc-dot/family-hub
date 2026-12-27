"""Titles/descriptions/schedule for week 1 and 2 videos in en/fr/es."""
import sys, json, datetime as dt
sys.path.insert(0, '/home/claude/war')
import war_eps, war_eps2, war_eps3, war_eps4, war_eps5, war_eps6, war_eps7, ser_eps6, ser_eps7, ser_eps, ser_eps2, ser_eps3, ser_eps4, ser_eps5, uw_tr, uw_tr2
UW = {**war_eps.E, **war_eps2.E, **war_eps3.E, **war_eps4.E, **war_eps5.E, **war_eps6.E, **war_eps7.E}; SE = ser_eps.E
def day_of(ep):  # Cover to Cover day + date
    n = int(''.join(c for c in ep if c.isdigit()))
    d = 28 + n; return d, dt.date(2026, 12, 19) + dt.timedelta(days=n)
READ = {29: ('Exodus 30–32', 'Exode 30–32', 'Éxodo 30–32'), 30: ('Exodus 33–34', 'Exode 33–34', 'Éxodo 33–34'), 31: ('Exodus 35–37', 'Exode 35–37', 'Éxodo 35–37'),
        32: ('Exodus 38–39', 'Exode 38–39', 'Éxodo 38–39'), 33: ('Exodus 40 & Leviticus 1–3', 'Exode 40 et Lévitique 1–3', 'Éxodo 40 y Levítico 1–3'),
        34: ('Leviticus 4–6', 'Lévitique 4–6', 'Levítico 4–6'), 35: ('Leviticus 7–9', 'Lévitique 7–9', 'Levítico 7–9'), 36: ('Leviticus 10–12', 'Lévitique 10–12', 'Levítico 10–12'),
        37: ('Leviticus 13–14', 'Lévitique 13–14', 'Levítico 13–14'), 38: ('Leviticus 15–16', 'Lévitique 15–16', 'Levítico 15–16'), 39: ('Leviticus 17–19', 'Lévitique 17–19', 'Levítico 17–19'),
        40: ('Leviticus 20–22', 'Lévitique 20–22', 'Levítico 20–22'), 41: ('Leviticus 23–24', 'Lévitique 23–24', 'Levítico 23–24'), 42: ('Leviticus 25–26', 'Lévitique 25–26', 'Levítico 25–26')}
READ.update({43: ('Leviticus 27 & Numbers 1', 'Lévitique 27 et Nombres 1', 'Levítico 27 y Números 1'), 44: ('Numbers 2–3', 'Nombres 2–3', 'Números 2–3'), 45: ('Numbers 4–5', 'Nombres 4–5', 'Números 4–5'), 46: ('Numbers 6–7', 'Nombres 6–7', 'Números 6–7'), 47: ('Numbers 8–10', 'Nombres 8–10', 'Números 8–10'), 48: ('Numbers 11–13', 'Nombres 11–13', 'Números 11–13'), 49: ('Numbers 14–15', 'Nombres 14–15', 'Números 14–15'), 50: ('Numbers 16–17', 'Nombres 16–17', 'Números 16–17'), 51: ('Numbers 18–20', 'Nombres 18–20', 'Números 18–20'), 52: ('Numbers 21–22', 'Nombres 21–22', 'Números 21–22'), 53: ('Numbers 23–25', 'Nombres 23–25', 'Números 23–25'), 54: ('Numbers 26–27', 'Nombres 26–27', 'Números 26–27'), 55: ('Numbers 28–30', 'Nombres 28–30', 'Números 28–30'), 56: ('Numbers 31–32', 'Nombres 31–32', 'Números 31–32'), 57: ('Numbers 33–34', 'Nombres 33–34', 'Números 33–34'), 58: ('Numbers 35–36', 'Nombres 35–36', 'Números 35–36'), 59: ('Deuteronomy 1–2', 'Deutéronome 1–2', 'Deuteronomio 1–2'), 60: ('Deuteronomy 3–4', 'Deutéronome 3–4', 'Deuteronomio 3–4'), 61: ('Deuteronomy 5–7', 'Deutéronome 5–7', 'Deuteronomio 5–7'), 62: ('Deuteronomy 8–10', 'Deutéronome 8–10', 'Deuteronomio 8–10'), 63: ('Deuteronomy 11–13', 'Deutéronome 11–13', 'Deuteronomio 11–13')})
# Week 6 on: readings follow the Cover to Cover 365-day plan exactly (app/covertocover.js READ list)
READ.update({64: ('Deuteronomy 17–20', 'Deutéronome 17–20', 'Deuteronomio 17–20'), 65: ('Deuteronomy 21–24', 'Deutéronome 21–24', 'Deuteronomio 21–24'),
             66: ('Deuteronomy 25–27', 'Deutéronome 25–27', 'Deuteronomio 25–27'), 67: ('Deuteronomy 28–29', 'Deutéronome 28–29', 'Deuteronomio 28–29'),
             68: ('Deuteronomy 30–32', 'Deutéronome 30–32', 'Deuteronomio 30–32'), 69: ('Deuteronomy 33–34 & Joshua 1', 'Deutéronome 33–34 et Josué 1', 'Deuteronomio 33–34 y Josué 1'),
             70: ('Joshua 2–6', 'Josué 2–6', 'Josué 2–6')})
READ.update({71: ('Joshua 7–8', 'Josué 7–8', 'Josué 7–8'), 72: ('Joshua 9–11', 'Josué 9–11', 'Josué 9–11'), 73: ('Joshua 12–14', 'Josué 12–14', 'Josué 12–14'),
             74: ('Joshua 15–17', 'Josué 15–17', 'Josué 15–17'), 75: ('Joshua 18–20', 'Josué 18–20', 'Josué 18–20'), 76: ('Joshua 21–23', 'Josué 21–23', 'Josué 21–23'),
             77: ('Joshua 24 & Judges 1–2', 'Josué 24 et Juges 1–2', 'Josué 24 y Jueces 1–2')})
UWT = {  # fr, es episode titles
 'uw1': ("Pendant que j'attendais", 'Mientras esperaba'), 'uw2': ('Ne bouge pas sans Lui', 'No te muevas sin Él'), 'uw3': ('Des cœurs bien disposés', 'Corazones dispuestos'),
 'uw4': ("Sainteté à l'Éternel", 'Santidad a Jehová'), 'uw5': ('La gloire remplit la maison', 'La gloria llenó la casa'), 'uw6': ('Ce qui a été pris', 'Lo que fue tomado'),
 'uw7': ("Le feu de devant l'Éternel", 'Fuego de delante de Jehová'), 'uw8': ('Le feu étranger', 'Fuego extraño'), 'uw9': ('Hors du camp', 'Fuera del campamento'),
 'uw10': ('Le bouc émissaire', 'El chivo expiatorio'), 'uw11': ('Le rapporteur', 'El chismoso'), 'uw12': ('Mis à part', 'Apartados'), 'uw13': ('Le saint repos', 'El santo reposo'),
 'uw14': ('Le jubilé', 'El jubileo')}
for _m in (war_eps3, war_eps4, war_eps5, war_eps6, war_eps7):
    for _k, _d in _m.E.items(): UWT[_k] = _d['fr_es_title']
TIMES = {('com', 'en'): '12:30 PM', ('uw', 'fr'): '1:00 PM', ('com', 'fr'): '1:30 PM', ('hed', 'fr'): '2:00 PM', ('hed', 'en'): '3:30 PM',
         ('uw', 'en'): '6:00 PM', ('uw', 'es'): '7:45 PM', ('com', 'es'): '8:15 PM', ('hed', 'es'): '8:45 PM'}
APP = 'https://covenant.crispusmundo.com'
SUB = 'https://www.youtube.com/@CommunityCovenantApp?sub_confirmation=1'
def item(ep, lang):
    if ep.startswith('uw'):
        n = int(ep[2:]); d, date = day_of(ep); s = 'uw'; S = UW[ep]; season = (n - 1) // 7 + 1; en_t = S['title'][0].title().replace("'S", "'s").replace("Don'T", "Don't")
        k = (n - 1) % 7 + 1; ref = READ[d]
        if lang == 'en':
            t = f"The Unseen War S{season} Ep {k}: {en_t} | {ref[0]} (KJV) | Spiritual Warfare Today"
            desc = f"The Unseen War, Season {season}, Episode {k}: {en_t}.\nWhat's happening in the unseen while you're living your everyday life? A modern story told alongside tonight's Cover to Cover reading, {ref[0]} (KJV).\n\nComment Received if this spoke to you.\nRead along every day, free: {APP}\nSubscribe: {SUB}\n\n#TheUnseenWar #SpiritualWarfare #CoverToCover #KJV #Bible"
        elif lang == 'fr':
            t = f"La guerre invisible S{season} Ép. {k} : {UWT[ep][0]} | {ref[1]} | Combat spirituel aujourd'hui"
            desc = f"La guerre invisible, saison {season}, épisode {k} : {UWT[ep][0]}.\nQue se passe-t-il dans l'invisible pendant que tu vis ta vie de tous les jours ? Une histoire d'aujourd'hui avec la lecture Cover to Cover du jour, {ref[1]} (Bible Darby).\n\nCommente Reçu si ce message t'a parlé.\nLis avec nous chaque jour, gratuitement : {APP}\nAbonne-toi : {SUB}\n\n#CombatSpirituel #Bible #CoverToCover #Foi"
        else:
            t = f"La guerra invisible T{season} Ep. {k}: {UWT[ep][1]} | {ref[2]} | Guerra espiritual hoy"
            desc = f"La guerra invisible, temporada {season}, episodio {k}: {UWT[ep][1]}.\n¿Qué está pasando en lo invisible mientras vives tu vida diaria? Una historia de hoy junto a la lectura Cover to Cover del día, {ref[2]} (Reina-Valera 1909).\n\nComenta Recibido si esto te habló.\nLee con nosotros cada día, gratis: {APP}\nSuscríbete: {SUB}\n\n#GuerraEspiritual #Biblia #CoverToCover #Fe"
    else:
        S = SE[ep]; s = S['series']; n = S['n']; d = 28 + n; date = dt.date(2026, 12, 19) + dt.timedelta(days=n); ref = READ[d]; tt = S['title'][{'en': 0, 'fr': 1, 'es': 2}[lang]]
        if s == 'com':
            t = {'en': f"Auntie Bisi vs. the Devil #{n}: {tt} 😂 | {ref[0]} #Shorts", 'fr': f"Tantie Bisi contre le Diable #{n} : {tt} 😂 | {ref[1]} #Shorts",
                 'es': f"La Tía Bisi contra el Diablo #{n}: {tt} 😂 | {ref[2]} #Shorts"}[lang]
            desc = {'en': f"The devil tried it again. Auntie Bisi answered with Scripture from today's Cover to Cover reading, {ref[0]} (KJV).\nComment Received if Auntie said it right.\nRead along free: {APP}\n#AuntieBisi #ChristianComedy #CoverToCover #Shorts",
                    'fr': f"Le diable a encore essayé. Tantie Bisi a répondu avec l'Écriture de la lecture Cover to Cover du jour, {ref[1]}.\nCommente Reçu si Tantie a bien parlé.\nLis gratuitement : {APP}\n#TantieBisi #HumourChrétien #Shorts",
                    'es': f"El diablo lo intentó otra vez. La Tía Bisi le respondió con la Escritura de la lectura Cover to Cover de hoy, {ref[2]}.\nComenta Recibido si la Tía lo dijo bien.\nLee gratis: {APP}\n#TíaBisi #HumorCristiano #Shorts"}[lang]
        else:
            k = (n - 1) % 7 + 1; sea = (n - 1) // 7 + 1
            t = {'en': f"The Broken Hedge S{sea} Ep {k}: {tt} | Cry Out for Mercy | {ref[0]} #Shorts", 'fr': f"La haie brisée S{sea} Ép. {k} : {tt} | Crie miséricorde | {ref[1]} #Shorts",
                 'es': f"El vallado roto T{sea} Ep. {k}: {tt} | Clama por misericordia | {ref[2]} #Shorts"}[lang]
            desc = {'en': f"\"Whoso breaketh an hedge, a serpent shall bite him\" (Ecclesiastes 10:8). A family drama about crying out for mercy, told alongside today's Cover to Cover reading, {ref[0]} (KJV).\nComment Received if you're crying out for mercy over your family.\nRead along free: {APP}\n#TheBrokenHedge #CryOutForMercy #Shorts",
                    'fr': f"« Qui renverse une clôture, un serpent le mordra » (Ecclésiaste 10:8). Un drame familial pour crier miséricorde, avec la lecture Cover to Cover du jour, {ref[1]}.\nCommente Reçu si tu cries miséricorde pour ta famille.\nLis gratuitement : {APP}\n#Miséricorde #Shorts",
                    'es': f"«Al que aportillare el vallado, le morderá la serpiente» (Eclesiastés 10:8). Un drama familiar sobre clamar por misericordia, junto a la lectura Cover to Cover de hoy, {ref[2]}.\nComenta Recibido si estás clamando misericordia por tu familia.\nLee gratis: {APP}\n#Misericordia #Shorts"}[lang]
    t = t[:100]
    return dict(ep=ep, lang=lang, series=s, day=d, date=str(date), time=TIMES[(s, lang)], title=t, desc=desc,
                file=(f'out_{ep}.mp4' if s == 'uw' and lang == 'en' else f'out_{ep}_{lang}.mp4'))
if __name__ == '__main__':
    eps = [f'uw{i}' for i in range(1, 43)] + [f'com{i}' for i in range(1, 43)] + [f'hed{i}' for i in range(1, 43)]
    M = [item(e, l) for e in eps for l in ('en', 'fr', 'es')]
    json.dump(M, open('/home/claude/war/meta.json', 'w'), indent=1, ensure_ascii=False); print(len(M)); print(M[0]['title']); print(M[50]['title'])
