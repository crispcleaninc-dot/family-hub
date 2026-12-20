"""Week 3 (Cover to Cover Days 43-49, Jan 3 - Jan 9): Auntie Bisi vs. the Devil eps 15-21, The Broken Hedge season 3 (Emeka and Ada).
One character per picture (Bisi shots and devil shots are separate) so the faces stay consistent."""
import sys
sys.path.insert(0, '/home/claude/war')
from ser_eps import (E, ep, BISI, DEVIL, FUN, VBIB, DRAMA, VUNSEEN, EMEKA, ADA, MAMA, CHIDI, VOICES)
import ser_eps2  # registers week 2 + extra voices (T, C)

NUM = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
       'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'twenty-one']
NFR = ['un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze',
       'quinze', 'seize', 'dix-sept', 'dix-huit', 'dix-neuf', 'vingt', 'vingt et un']
NES = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce',
       'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte', 'veintiuno']
NAMED = VUNSEEN.replace(', no text, no logos', ', no logos')

def TC(n, t):
    return ('n0', None, 'N', (f"Auntie Bisi versus the Devil. Episode {NUM[n-1]}. {t[0]}.", f"Tantie Bisi contre le Diable. Épisode {NFR[n-1]}. {t[1]}.",
                              f"La Tía Bisi contra el Diablo. Episodio {NES[n-1]}. {t[2]}."))
def CC(n, r):
    last = n in (21, 35)
    return ('n9', None, 'N', (f"Tonight in Cover to Cover, {r[0]}. Comment Received if Auntie said it right. " + ("Auntie Bisi will be back." if last else "And follow for tomorrow's round."),
                              f"Ce soir dans Cover to Cover, {r[1]}. Commente Reçu si Tantie a bien parlé. " + ("Tantie Bisi reviendra." if last else "Et abonne-toi pour la suite demain."),
                              f"Esta noche en Cover to Cover, {r[2]}. Comenta Recibido si la Tía lo dijo bien. " + ("La Tía Bisi volverá." if last else "Y síguenos para la próxima ronda mañana.")))
def COM(n, t, rows, reading, shots):
    ep(f'com{n}', 'com', n, t, [TC(n, t), *rows, CC(n, reading)], shots)
def B(x, sc): return f"{BISI} {x}, {sc}" + FUN
def D(x, sc): return f"{DEVIL} {x}, {sc}" + FUN

COM(15, ('Count Me In', 'Compte-moi', 'Cuéntame'), [
 ('d1', 'c15_a', 'D', ("Auntie, the church is counting volunteers for the new year. You are sixty-five. Just let the young people go. Rest.",
                      "Tantie, l'église compte les volontaires pour la nouvelle année. Tu as soixante-cinq ans. Laisse les jeunes y aller. Repose-toi.",
                      "Tía, la iglesia está contando voluntarios para el año nuevo. Tienes sesenta y cinco años. Deja que vayan los jóvenes. Descansa.")),
 ('b1', 'c15_b', 'B', ("Rest? When God counted His army, He started at twenty years old. He never said stop at sixty-five.",
                      "Me reposer ? Quand Dieu a compté son armée, il a commencé à vingt ans. Il n'a jamais dit : arrête-toi à soixante-cinq.",
                      "¿Descansar? Cuando Dios contó su ejército, empezó desde los veinte años. Nunca dijo que se parara a los sesenta y cinco.")),
 ('v1', 'c15_c', 'N', 'V:Numbers 1:3'),
 ('b2', 'c15_d', 'B', ("Ushering. Choir. Kitchen. Prayer line. Write my name on all of them.", "Accueil. Chorale. Cuisine. Ligne de prière. Écris mon nom partout.",
                      "Ujieres. Coro. Cocina. Cadena de oración. Escribe mi nombre en todas.")),
 ('d2', 'c15_e', 'D', ("All of them? Even parking?", "Tout ? Même le parking ?", "¿Todas? ¿Hasta el estacionamiento?")),
 ('b3', 'c15_d', 'B', ("Especially parking. That is where I catch you.", "Surtout le parking. C'est là que je t'attrape.", "Sobre todo el estacionamiento. Ahí es donde te agarro.")),
], ('Leviticus twenty-seven and Numbers one', 'Lévitique vingt-sept et Nombres un', 'Levítico veintisiete y Números uno'), {
 'c15_a': D("leaning over a church sign-up table with a sly grin, pointing at a clipboard", "in a church fellowship hall"),
 'c15_b': B("standing tall with her hands on her hips, offended, holding a big Bible", "in a church fellowship hall"),
 'c15_c': "Israelite scribes writing names on scrolls as young men of every tribe line up before Moses in the wilderness camp" + VBIB,
 'c15_d': B("writing her own name in big letters down a whole column of a volunteer sign-up sheet on a clipboard, satisfied", "in a church fellowship hall"),
 'c15_e': D("staring at a clipboard in horror, horns drooping", "in a church fellowship hall"),
})

COM(16, ('My Seat', 'Ma place', 'Mi asiento'), [
 ('d1', 'c16_a', 'D', ("Good morning, Auntie. Somebody new is sitting in your seat. Third row. Left side. Your seat for twenty-two years.",
                      "Bonjour, Tantie. Quelqu'un de nouveau est assis à ta place. Troisième rang. À gauche. Ta place depuis vingt-deux ans.",
                      "Buenos días, Tía. Alguien nuevo está sentado en tu asiento. Tercera fila. Lado izquierdo. Tu asiento desde hace veintidós años.")),
 ('b1', 'c16_b', 'B', ("I see her. Visitor. Nice shoes.", "Je la vois. Une visiteuse. Jolies chaussures.", "La veo. Visitante. Lindos zapatos.")),
 ('d2', 'c16_a', 'D', ("Aren't you going to say something? Every tribe had its own place! It is in the Bible!",
                      "Tu ne vas rien dire ? Chaque tribu avait sa place ! C'est dans la Bible !",
                      "¿No vas a decir nada? ¡Cada tribu tenía su lugar! ¡Está en la Biblia!")),
 ('b2', 'c16_c', 'B', ("You read Numbers two and missed the middle of it. Read it again.", "Tu as lu Nombres deux et tu as raté le milieu. Relis.",
                      "Leíste Números dos y te saltaste el centro. Léelo otra vez.")),
 ('v1', 'c16_d', 'N', 'V:Numbers 2:2'),
 ('b3', 'c16_e', 'B', ("Every camp faced the tabernacle. Not the seat. I will sit beside the visitor. God is still in the middle.",
                      "Chaque camp faisait face au tabernacle. Pas à la chaise. Je m'assiérai à côté de la visiteuse. Dieu est toujours au milieu.",
                      "Cada campamento miraba al tabernáculo. No al asiento. Me sentaré al lado de la visitante. Dios sigue en medio.")),
], ('Numbers two and three', 'Nombres deux et trois', 'Números dos y tres'), {
 'c16_a': D("whispering eagerly from behind a church pillar, pointing toward the pews", "in a church sanctuary on Sunday morning"),
 'c16_b': B("standing in a church aisle in her Sunday best, looking calmly toward the pews over her reading glasses", "in a church sanctuary on Sunday morning"),
 'c16_c': B("tapping a page of her open Bible with one finger, giving a knowing look", "in a church sanctuary on Sunday morning"),
 'c16_d': "the tribes of Israel camped in a great square around the tabernacle, each under its own colored banner, the cloud resting above it" + VBIB,
 'c16_e': B("sitting happily in a church pew beside a smiling young woman visitor, sharing her Bible with her", "in a church sanctuary on Sunday morning"),
})

COM(17, ("Don't Touch", 'Touche pas', 'No toques'), [
 ('d1', 'c17_a', 'D', ("Auntie, let me help you clean up the church. I'll carry the communion trays. And the anointing oil. And the pulpit Bible.",
                      "Tantie, laisse-moi t'aider à ranger l'église. Je porterai les plateaux de la sainte cène. Et l'huile d'onction. Et la Bible de la chaire.",
                      "Tía, déjame ayudarte a recoger la iglesia. Yo llevo las bandejas de la santa cena. Y el aceite de la unción. Y la Biblia del púlpito.")),
 ('b1', 'c17_b', 'B', ("Put. It. Down.", "Pose. Ça. Tout. De suite.", "Suél. Ta. Lo.")),
 ('d2', 'c17_a', 'D', ("I'm just being helpful!", "Je veux juste rendre service !", "¡Solo estoy ayudando!")),
 ('b2', 'c17_c', 'B', ("In Numbers four, God told even the Levites, cover the holy things before you carry them. Do not touch them, or you die.",
                      "Dans Nombres quatre, Dieu a dit même aux Lévites : couvrez les choses saintes avant de les porter. N'y touchez pas, sinon vous mourrez.",
                      "En Números cuatro, Dios les dijo hasta a los levitas: cubran las cosas santas antes de cargarlas. No las toquen, o morirán.")),
 ('v1', 'c17_d', 'N', 'V:Numbers 4:15'),
 ('b3', 'c17_e', 'B', ("And you are not even a Levite. Go and stack chairs.", "Et toi, tu n'es même pas Lévite. Va empiler les chaises.",
                      "Y tú ni siquiera eres levita. Ve a apilar sillas.")),
 ('d3', 'c17_f', 'D', ("Chairs. Fine.", "Les chaises. D'accord.", "Sillas. Está bien.")),
], ('Numbers four and five', 'Nombres quatre et cinq', 'Números cuatro y cinco'), {
 'c17_a': D("reaching eagerly with both hands toward a silver communion tray on an altar table, grinning", "in an empty church sanctuary after service"),
 'c17_b': B("pointing one finger sharply with a fierce stare, her other hand on her hip", "in an empty church sanctuary after service"),
 'c17_c': B("holding up her open Bible and reading from it sternly over her glasses", "in an empty church sanctuary after service"),
 'c17_d': "Levites carefully carrying the covered ark of the covenant on poles, wrapped in blue cloth, through the wilderness camp" + VBIB,
 'c17_e': B("pointing toward a tall stack of folding chairs, unimpressed", "in an empty church sanctuary after service"),
 'c17_f': D("sulking while carrying a tall stack of folding chairs that wobbles", "in an empty church sanctuary after service"),
})

COM(18, ('The Blessing', 'La bénédiction', 'La bendición'), [
 ('d1', 'c18_a', 'D', ("Auntie! That taxi just cut you off and splashed your church dress! Say it. Say the word. You know the word.",
                      "Tantie ! Ce taxi vient de te couper la route et d'éclabousser ta robe d'église ! Dis-le. Dis le mot. Tu sais lequel.",
                      "¡Tía! ¡Ese taxi te cerró el paso y te salpicó el vestido de la iglesia! Dilo. Di la palabra. Tú sabes cuál.")),
 ('b1', 'c18_b', 'B', ("Oh, I will say it. Loudly.", "Oh, je vais le dire. Fort.", "Ay, lo voy a decir. Fuerte.")),
 ('b2', 'c18_c', 'B', ("Driver! Numbers six! The Lord bless thee, and keep thee! The Lord make his face shine upon thee! And give you better brakes!",
                      "Chauffeur ! Nombres six ! L'Éternel te bénisse et te garde ! L'Éternel fasse lever la lumière de sa face sur toi ! Et te donne de meilleurs freins !",
                      "¡Chofer! ¡Números seis! ¡Jehová te bendiga y te guarde! ¡Haga resplandecer Jehová su rostro sobre ti! ¡Y te dé mejores frenos!")),
 ('v1', 'c18_d', 'N', 'V:Numbers 6:24'),
 ('d2', 'c18_e', 'D', ("No! Not the blessing! Anything but the blessing!", "Non ! Pas la bénédiction ! Tout sauf la bénédiction !", "¡No! ¡La bendición no! ¡Cualquier cosa menos la bendición!")),
 ('b3', 'c18_f', 'B', ("And you too. The Lord give thee peace. Go and find some.", "Et toi aussi. Que l'Éternel te donne la paix. Va en chercher.",
                      "Y a ti también. Jehová te dé paz. Ve a buscar un poco.")),
], ('Numbers six and seven', 'Nombres six et sept', 'Números seis y siete'), {
 'c18_a': D("pointing angrily down a city street, grinning eagerly", "on a wet city sidewalk after rain"),
 'c18_b': B("in a church dress with muddy splash marks on the hem, inhaling deeply with a determined face", "on a wet city sidewalk after rain"),
 'c18_c': B("shouting joyfully with both hands raised toward a yellow taxi driving away", "on a wet city sidewalk after rain"),
 'c18_d': "Aaron the high priest lifting both hands over the people of Israel, blessing them, golden sunlight" + VBIB,
 'c18_e': D("covering his ears and stumbling backward with smoke rising from his tail", "on a wet city sidewalk after rain"),
 'c18_f': B("waving a cheerful goodbye with a gloved hand, smiling serenely", "on a wet city sidewalk after rain"),
})

COM(19, ('Blow the Trumpet', 'Sonne de la trompette', 'Toca la trompeta'), [
 ('d1', 'c19_a', 'D', ("Shh. I turned off her prayer alarm. Five A.M. She will sleep until nine. Peaceful. Quiet. Prayerless.",
                      "Chut. J'ai éteint son réveil de prière. Cinq heures du matin. Elle va dormir jusqu'à neuf heures. Paisible. Silencieuse. Sans prière.",
                      "Shh. Le apagué la alarma de oración. Cinco de la mañana. Va a dormir hasta las nueve. Tranquila. Callada. Sin orar.")),
 ('b1', 'c19_b', 'B', ("Five A.M. You think my alarm is a phone? My alarm is the Holy Ghost.", "Cinq heures. Tu crois que mon réveil, c'est un téléphone ? Mon réveil, c'est le Saint-Esprit.",
                      "Cinco de la mañana. ¿Crees que mi alarma es un teléfono? Mi alarma es el Espíritu Santo.")),
 ('b2', 'c19_c', 'B', ("And Numbers ten says when the enemy comes, blow the trumpet.", "Et Nombres dix dit : quand l'ennemi vient, sonne de la trompette.",
                      "Y Números diez dice que cuando venga el enemigo, toques la trompeta.")),
 ('v1', 'c19_d', 'N', 'V:Numbers 10:9'),
 ('d2', 'c19_e', 'D', ("Is that a vuvuzela?", "C'est une vuvuzela ?", "¿Eso es una vuvuzela?")),
 ('b3', 'c19_f', 'B', ("World Cup, two thousand ten. Still works.", "Coupe du monde deux mille dix. Elle marche toujours.", "Mundial dos mil diez. Todavía funciona.")),
], ('Numbers eight to ten', 'Nombres huit à dix', 'Números ocho al diez'), {
 'c19_a': D("tiptoeing in a dark bedroom holding a smartphone with a sneaky grin, finger to his lips", "in a dim bedroom before dawn"),
 'c19_b': B("sitting bolt upright in bed in a satin bonnet, eyes wide open, wide awake", "in a dim bedroom before dawn"),
 'c19_c': B("in a nightgown and satin bonnet holding up a long plastic vuvuzela with a fierce grin", "in a dim bedroom before dawn"),
 'c19_d': "two Israelite priests blowing long silver trumpets on a ridge as the army of Israel gathers below at dawn" + VBIB,
 'c19_e': D("pressed flat against a bedroom wall with his hands over his ears, eyes squeezed shut", "in a dim bedroom before dawn"),
 'c19_f': B("blowing a long plastic vuvuzela with puffed cheeks, eyes closed in joy", "in a dim bedroom before dawn"),
})

COM(20, ('Quails', 'Les cailles', 'Las codornices'), [
 ('d1', 'c20_a', 'D', ("Auntie, day three of your fast. Remember the suya on Saturday? Spicy. Hot. Smoky. Just one stick.",
                      "Tantie, troisième jour de ton jeûne. Tu te souviens du suya de samedi ? Épicé. Chaud. Fumé. Juste une brochette.",
                      "Tía, tercer día de tu ayuno. ¿Te acuerdas del suya del sábado? Picante. Caliente. Ahumado. Solo un palito.")),
 ('b1', 'c20_b', 'B', ("Ah. You are doing what you did in the wilderness. Making people remember Egypt.",
                      "Ah. Tu fais ce que tu as fait dans le désert. Tu fais regretter l'Égypte aux gens.",
                      "Ah. Estás haciendo lo mismo que en el desierto. Haciendo que la gente se acuerde de Egipto.")),
 ('v1', 'c20_c', 'N', 'V:Numbers 11:5'),
 ('b2', 'c20_d', 'B', ("They begged for meat. God sent quails until it came out of their noses.", "Ils ont réclamé de la viande. Dieu a envoyé des cailles jusqu'à ce que ça leur sorte par le nez.",
                      "Pidieron carne. Dios mandó codornices hasta que les salió por la nariz.")),
 ('d2', 'c20_e', 'D', ("So... is that a yes to the suya?", "Donc... c'est oui pour le suya ?", "Entonces... ¿eso es un sí al suya?")),
 ('b3', 'c20_f', 'B', ("It is a yes to manna. Pass me my water.", "C'est oui pour la manne. Passe-moi mon eau.", "Es un sí al maná. Pásame mi agua.")),
], ('Numbers eleven to thirteen', 'Nombres onze à treize', 'Números once al trece'), {
 'c20_a': D("waving a smoking stick of spicy suya skewered meat under someone's nose with a sly grin", "in a cozy living room"),
 'c20_b': B("sitting on a sofa with her eyes closed and arms folded, refusing to look", "in a cozy living room"),
 'c20_c': "Israelites in the wilderness grumbling and pointing back toward Egypt, baskets of manna on the ground ignored" + VBIB,
 'c20_d': B("holding up her Bible with a triumphant smile, one finger raised", "in a cozy living room"),
 'c20_e': D("hopefully holding out a stick of suya with puppy eyes", "in a cozy living room"),
 'c20_f': B("happily sipping a tall glass of water with her eyes closed", "in a cozy living room"),
})

COM(21, ('Another Spirit', 'Un autre esprit', 'Otro espíritu'), [
 ('d1', 'c21_a', 'D', ("Breaking news, Auntie. Prices are up. Rent is up. Everybody says this new year will be terrible. Giants everywhere.",
                      "Flash spécial, Tantie. Les prix montent. Les loyers montent. Tout le monde dit que cette nouvelle année sera terrible. Des géants partout.",
                      "Última hora, Tía. Los precios suben. La renta sube. Todos dicen que este año nuevo va a ser terrible. Gigantes por todas partes.")),
 ('b1', 'c21_b', 'B', ("Twelve men went to spy the land. Ten came back with your report.", "Douze hommes sont allés explorer le pays. Dix sont revenus avec ton rapport.",
                      "Doce hombres fueron a espiar la tierra. Diez volvieron con tu informe.")),
 ('d2', 'c21_a', 'D', ("And they were right!", "Et ils avaient raison !", "¡Y tenían razón!")),
 ('b2', 'c21_c', 'B', ("They died in the wilderness. But Caleb?", "Ils sont morts dans le désert. Mais Caleb ?", "Murieron en el desierto. ¿Pero Caleb?")),
 ('v1', 'c21_d', 'N', 'V:Numbers 14:24'),
 ('b3', 'c21_e', 'B', ("I have another spirit. Switch off that television. Auntie Bisi is going into the new year with a different report.",
                      "J'ai un autre esprit. Éteins cette télévision. Tantie Bisi entre dans la nouvelle année avec un autre rapport.",
                      "Tengo otro espíritu. Apaga esa televisión. La Tía Bisi entra al año nuevo con otro informe.")),
], ('Numbers fourteen and fifteen', 'Nombres quatorze et quinze', 'Números catorce y quince'), {
 'c21_a': D("standing beside a television showing a gloomy news broadcast, pointing at it with a sly grin", "in a cozy living room at night"),
 'c21_b': B("sitting in an armchair with her arms folded, unimpressed, her Bible on her lap", "in a cozy living room at night"),
 'c21_c': B("leaning forward in an armchair with a knowing smile, one finger raised", "in a cozy living room at night"),
 'c21_d': "Caleb, a strong gray-bearded Israelite man, standing on a hilltop pointing confidently toward a fertile green land while frightened men stand behind him" + VBIB,
 'c21_e': B("clicking a television remote with a triumphant smile as the screen goes dark", "in a cozy living room at night"),
})

# ---------------- The Broken Hedge, Season 3: Emeka and Ada ----------------
HT3 = {15: ('One Secret at a Time', 'Un secret à la fois', 'Un secreto a la vez'), 16: ('In the Midst', 'Au milieu', 'En medio'),
       17: ('Confess It', 'Confesse-le', 'Confiésalo'), 18: ('The Lord Bless Thee', "Que l'Éternel te bénisse", 'Jehová te bendiga'),
       19: ('The Trumpet', 'La trompette', 'La trompeta'), 20: ('Speaking Against', 'Parler contre', 'Hablar contra'),
       21: ('The Rope Is Broken', 'La corde est brisée', 'La soga se rompió')}
def TH(n):
    t = HT3[n]; k = n - 14
    return ('n0', None, 'N', (f"The Broken Hedge. Season three. Episode {NUM[k-1]}. {t[0]}.", f"La haie brisée. Saison trois. Épisode {NFR[k-1]}. {t[1]}.",
                              f"El vallado roto. Temporada tres. Episodio {NES[k-1]}. {t[2]}."))
def CH(n):
    if n == 21:
        return ('n9', None, 'N', ("The Broken Hedge will return. Comment Received if you are crying out for mercy over your marriage. And read along every day, free, on Community Covenant.",
                                  "La haie brisée reviendra. Commente Reçu si tu cries miséricorde pour ton mariage. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                                  "El vallado roto volverá. Comenta Recibido si clamas por misericordia por tu matrimonio. Y lee con nosotros cada día, gratis, en Community Covenant."))
    t = HT3[n + 1]
    return ('n9', None, 'N', (f"Tomorrow, on The Broken Hedge: {t[0]}. Comment Received if you are crying out for mercy over your family. And read along every day, free, on Community Covenant.",
                              f"Demain, dans La haie brisée : {t[1]}. Commente Reçu si tu cries miséricorde pour ta famille. Et lis avec nous chaque jour, gratuitement, sur Community Covenant.",
                              f"Mañana, en El vallado roto: {t[2]}. Comenta Recibido si clamas por misericordia por tu familia. Y lee con nosotros cada día, gratis, en Community Covenant."))
def HED(n, rows, shots):
    ep(f'hed{n}', 'hed', n, HT3[n], [TH(n), *rows, CH(n)], shots)
SECRET = "a dark shadowy figure made of black smoke with faint ember eyes, lying stretched out on its side in the middle of a bed between a sleeping married couple"

HED(15, [
 ('n1', 'h15_a', 'N', ("Chidi was back on his feet. The hedge was standing. But in Emeka and Ada's bedroom, something else had moved in. Quietly. One secret at a time.",
                      "Chidi s'était relevé. La haie tenait. Mais dans la chambre d'Emeka et Ada, autre chose s'était installé. Sans bruit. Un secret à la fois.",
                      "Chidi estaba de pie otra vez. El vallado seguía en pie. Pero en el cuarto de Emeka y Ada, algo más se había mudado. En silencio. Un secreto a la vez.")),
 ('n2', 'h15_b', 'N', ("Emeka's business had a bad year. He was too proud to say it. So he borrowed. Then he borrowed again to pay the first loan. And he told no one.",
                      "L'entreprise d'Emeka avait eu une mauvaise année. Il était trop fier pour le dire. Alors il a emprunté. Puis il a encore emprunté pour payer le premier prêt. Et il ne l'a dit à personne.",
                      "El negocio de Emeka tuvo un mal año. Era demasiado orgulloso para decirlo. Así que pidió prestado. Luego pidió otra vez para pagar el primer préstamo. Y no se lo dijo a nadie.")),
 ('n3', 'h15_c', 'N', ("Even the tithe money went to the lender. Every month, he smiled in church and put an empty envelope in the basket.",
                      "Même l'argent de la dîme allait au prêteur. Chaque mois, il souriait à l'église et mettait une enveloppe vide dans le panier.",
                      "Hasta el dinero del diezmo se iba al prestamista. Cada mes sonreía en la iglesia y ponía un sobre vacío en la canasta.")),
 ('v1', 'h15_d', 'N', 'V:Leviticus 27:30'),
 ('n4', 'h15_e', 'N', ("Ada felt the distance but could not name it. He came to bed late. He kept his phone face down. And she started keeping secrets of her own.",
                      "Ada sentait la distance sans pouvoir la nommer. Il se couchait tard. Il gardait son téléphone à l'envers. Et elle a commencé à avoir ses propres secrets.",
                      "Ada sentía la distancia pero no sabía qué era. Él se acostaba tarde. Dejaba el teléfono boca abajo. Y ella empezó a guardar sus propios secretos.")),
 ('n5', 'h15_f', 'N', ("In the unseen, the thing that had moved in did not need to break anything. It only needed to lie down between them. And wait.",
                      "Dans l'invisible, la chose qui s'était installée n'avait rien besoin de casser. Il lui suffisait de s'allonger entre eux. Et d'attendre.",
                      "En lo invisible, lo que se había mudado no necesitaba romper nada. Solo necesitaba acostarse entre ellos. Y esperar.")),
 ('m1', 'h15_g', 'M', ("Lord, something is in my son's house that I cannot see. Show me where the hedge is open.", "Seigneur, il y a dans la maison de mon fils quelque chose que je ne vois pas. Montre-moi où la haie est ouverte.",
                      "Señor, hay algo en la casa de mi hijo que no puedo ver. Muéstrame dónde está abierto el vallado.")),
], {
 'h15_a': f"{EMEKA} and {ADA} lying in bed at night with their backs turned to each other, a phone glowing face down on the nightstand" + DRAMA,
 'h15_b': f"{EMEKA} sitting alone in a parked car at night reading a loan document by the light of his phone, worried" + DRAMA,
 'h15_c': f"{EMEKA} smiling stiffly while dropping a thin empty envelope into a church offering basket" + DRAMA,
 'h15_d': "an Israelite farmer bringing a tenth of his grain harvest and sheep to the priests at the tabernacle" + VBIB,
 'h15_e': f"{ADA} sitting on the edge of a bed at night looking toward a closed door, hiding her own phone in a drawer" + DRAMA,
 'h15_f': SECRET + VUNSEEN,
 'h15_g': f"{MAMA} kneeling beside her bed at night with a small oil lamp, hands clasped, eyes closed" + DRAMA,
})

HED(16, [
 ('n1', 'h16_a', 'N', ("Previously, Emeka hid his loans from Ada. And something in the unseen lay down between them.",
                      "Précédemment, Emeka a caché ses prêts à Ada. Et dans l'invisible, quelque chose s'est allongé entre eux.",
                      "Anteriormente, Emeka le ocultó sus préstamos a Ada. Y en lo invisible, algo se acostó entre ellos.")),
 ('n2', 'h16_b', 'N', ("By the next week, Emeka was sleeping on the couch in the parlour. He said it was his back. Ada said nothing. The children noticed everything.",
                      "La semaine suivante, Emeka dormait sur le canapé du salon. Il disait que c'était son dos. Ada ne disait rien. Les enfants remarquaient tout.",
                      "A la semana siguiente, Emeka dormía en el sofá de la sala. Decía que era la espalda. Ada no decía nada. Los hijos lo notaban todo.")),
 ('n3', 'h16_c', 'N', ("Mama Nkechi came for Sunday lunch and saw it at once. A family scattered in one house. Everyone in a different room. Nobody in the middle.",
                      "Maman Nkechi est venue déjeuner le dimanche et l'a vu tout de suite. Une famille dispersée dans une seule maison. Chacun dans une pièce. Personne au milieu.",
                      "Mamá Nkechi vino al almuerzo del domingo y lo vio enseguida. Una familia dispersa en una sola casa. Cada uno en un cuarto distinto. Nadie en el centro.")),
 ('m1', 'h16_d', 'M', ("In the wilderness, every tribe camped facing the tabernacle. That is how they stayed one people. What is your house facing, Emeka?",
                      "Dans le désert, chaque tribu campait face au tabernacle. C'est comme ça qu'ils restaient un seul peuple. Vers quoi ta maison est-elle tournée, Emeka ?",
                      "En el desierto, cada tribu acampaba mirando al tabernáculo. Así seguían siendo un solo pueblo. ¿Hacia dónde mira tu casa, Emeka?")),
 ('v1', 'h16_e', 'N', 'V:Numbers 2:2'),
 ('e1', 'h16_f', 'E', ("Mama, it's just a hard season. I'm handling it.", "Maman, c'est juste une période difficile. Je gère.", "Mamá, es solo una temporada difícil. Lo tengo bajo control.")),
 ('m2', 'h16_f', 'M', ("A man who says I am handling it alone is a man with a secret. Bring the Bible to the dining table tonight. All of you.",
                      "Un homme qui dit je gère tout seul est un homme qui a un secret. Ce soir, apportez la Bible à la table. Tous.",
                      "Un hombre que dice lo tengo bajo control solo es un hombre con un secreto. Esta noche traigan la Biblia a la mesa. Todos.")),
 ('n4', 'h16_g', 'N', ("That night, for the first time in months, the whole family sat around one table. Nobody talked about the loan. But in the unseen, the thing in the bedroom lifted its head.",
                      "Ce soir-là, pour la première fois depuis des mois, toute la famille s'est assise autour d'une seule table. Personne n'a parlé du prêt. Mais dans l'invisible, la chose dans la chambre a levé la tête.",
                      "Esa noche, por primera vez en meses, toda la familia se sentó alrededor de una mesa. Nadie habló del préstamo. Pero en lo invisible, la cosa del cuarto levantó la cabeza.")),
], {
 'h16_a': SECRET + VUNSEEN,
 'h16_b': f"{EMEKA} lying awake on a living room couch under a thin blanket at night, a teenage child peeking from a hallway" + DRAMA,
 'h16_c': f"{MAMA} standing in a Lagos family living room at Sunday lunchtime, looking around at empty chairs with a knowing frown" + DRAMA,
 'h16_d': f"{MAMA} speaking firmly to {EMEKA} across a dining table, one finger raised" + DRAMA,
 'h16_e': "the tabernacle at the center of the camp of Israel with tribes facing it from all four sides under their banners" + VBIB,
 'h16_f': f"{EMEKA} rubbing his forehead defensively while {MAMA} points to a Bible on the dining table" + DRAMA,
 'h16_g': f"a Nigerian family of five sitting together around a dining table at night with an open Bible in the middle, {MAMA} at the head" + DRAMA,
})

HED(17, [
 ('n1', 'h17_a', 'N', ("Previously, Mama brought the family back to one table. But the secret was still in the house.",
                      "Précédemment, Maman a ramené la famille autour d'une seule table. Mais le secret était toujours dans la maison.",
                      "Anteriormente, Mamá reunió a la familia en una sola mesa. Pero el secreto seguía en la casa.")),
 ('n2', 'h17_b', 'N', ("On Tuesday, a letter came to the house. Final notice. Ada opened it. Four loans. Two lenders. And her husband's signature on every page.",
                      "Mardi, une lettre est arrivée à la maison. Dernier avis. Ada l'a ouverte. Quatre prêts. Deux prêteurs. Et la signature de son mari sur chaque page.",
                      "El martes llegó una carta a la casa. Último aviso. Ada la abrió. Cuatro préstamos. Dos prestamistas. Y la firma de su esposo en cada página.")),
 ('a1', 'h17_c', 'A', ("Twelve years of marriage, Emeka. You lied to me in my own bed. How long?", "Douze ans de mariage, Emeka. Tu m'as menti dans mon propre lit. Depuis combien de temps ?",
                      "Doce años de matrimonio, Emeka. Me mentiste en mi propia cama. ¿Desde cuándo?")),
 ('e1', 'h17_d', 'E', ("Since June. I wanted to fix it before you knew. I was ashamed.", "Depuis juin. Je voulais régler ça avant que tu le saches. J'avais honte.",
                      "Desde junio. Quería arreglarlo antes de que supieras. Tenía vergüenza.")),
 ('n3', 'h17_e', 'N', ("In tonight's Cover to Cover, God said the one who hides a trespass must confess it. And make it right. Out loud.",
                      "Dans le Cover to Cover de ce soir, Dieu a dit que celui qui cache une faute doit la confesser. Et réparer. À voix haute.",
                      "En el Cover to Cover de esta noche, Dios dijo que el que esconde una falta debe confesarla. Y repararla. En voz alta.")),
 ('v1', 'h17_e', 'N', 'V:Numbers 5:7'),
 ('n4', 'h17_f', 'N', ("Emeka sat on the floor and told her everything. Every loan. Every empty envelope. Then Ada was quiet a long time. And she said, I have something to tell you too.",
                      "Emeka s'est assis par terre et lui a tout dit. Chaque prêt. Chaque enveloppe vide. Ada est restée longtemps silencieuse. Puis elle a dit : Moi aussi, j'ai quelque chose à te dire.",
                      "Emeka se sentó en el piso y le contó todo. Cada préstamo. Cada sobre vacío. Ada se quedó callada mucho tiempo. Y dijo: Yo también tengo algo que contarte.")),
 ('n5', 'h17_g', 'N', ("In the unseen, the thing between them had to move over. Because secrets only rule in the dark. And the light had just come on.",
                      "Dans l'invisible, la chose entre eux a dû se pousser. Parce que les secrets ne règnent que dans le noir. Et la lumière venait de s'allumer.",
                      "En lo invisible, la cosa que estaba entre ellos tuvo que hacerse a un lado. Porque los secretos solo mandan en la oscuridad. Y la luz acababa de encenderse.")),
], {
 'h17_a': f"{MAMA} walking out of a family house at night, looking back at a lit upstairs window with concern" + DRAMA,
 'h17_b': f"{ADA} standing at a kitchen counter holding an opened letter with a red FINAL NOTICE stamp, shocked" + DRAMA,
 'h17_c': f"{ADA} holding up papers and confronting someone in a bedroom at night, eyes full of tears" + DRAMA,
 'h17_d': f"{EMEKA} sitting on the edge of a bed with his head bowed and hands clasped, ashamed, bedroom at night" + DRAMA,
 'h17_e': "an Israelite man confessing before a priest at the tabernacle, placing silver coins on the ground to make restitution" + VBIB,
 'h17_f': f"{EMEKA} sitting on a bedroom floor against the bed while {ADA} sits on the bed above him, both quiet and emotional, a lamp lit" + DRAMA,
 'h17_g': "a shadowy smoke figure on a bed shrinking back as a beam of golden light floods through a bedroom window" + VUNSEEN,
})

HED(18, [
 ('n1', 'h18_a', 'N', ("Previously, Emeka confessed the loans. And Ada said, I have something to tell you too.",
                      "Précédemment, Emeka a confessé les prêts. Et Ada a dit : Moi aussi, j'ai quelque chose à te dire.",
                      "Anteriormente, Emeka confesó los préstamos. Y Ada dijo: Yo también tengo algo que contarte.")),
 ('a1', 'h18_b', 'A', ("For three months I have been talking to my old classmate on Facebook. Every night. Nothing happened. But I was waiting for something to happen.",
                      "Depuis trois mois, je parle avec un ancien camarade de classe sur Facebook. Tous les soirs. Il ne s'est rien passé. Mais j'attendais qu'il se passe quelque chose.",
                      "Desde hace tres meses hablo con un antiguo compañero de clase por Facebook. Todas las noches. No pasó nada. Pero estaba esperando que pasara algo.")),
 ('n2', 'h18_c', 'N', ("Emeka didn't shout. He couldn't. He had just been forgiven. So he reached for her hand instead.",
                      "Emeka n'a pas crié. Il ne pouvait pas. On venait de lui pardonner. Alors il a pris sa main.",
                      "Emeka no gritó. No podía. Acababan de perdonarlo. Así que le tomó la mano.")),
 ('n3', 'h18_d', 'N', ("On Sunday they went to Mama's house together. She did not lecture them. She put one hand on each head, and she spoke what God gave Aaron to speak.",
                      "Le dimanche, ils sont allés ensemble chez Maman. Elle ne leur a pas fait la morale. Elle a posé une main sur chaque tête, et elle a prononcé ce que Dieu a donné à Aaron de dire.",
                      "El domingo fueron juntos a casa de Mamá. No les sermoneó. Puso una mano en cada cabeza y declaró lo que Dios le dio a Aarón para decir.")),
 ('v1', 'h18_e', 'N', 'V:Numbers 6:24'),
 ('v2', 'h18_e', 'N', 'V:Numbers 6:25'),
 ('v3', 'h18_e', 'N', 'V:Numbers 6:26'),
 ('n4', 'h18_f', 'N', ("That night, they prayed together for the first time in years. Awkward. Short. Holding hands. And in the unseen, the bed was only big enough for two again.",
                      "Ce soir-là, ils ont prié ensemble pour la première fois depuis des années. Maladroitement. Brièvement. Main dans la main. Et dans l'invisible, le lit n'était de nouveau assez grand que pour deux.",
                      "Esa noche oraron juntos por primera vez en años. Torpes. Cortos. Tomados de la mano. Y en lo invisible, la cama volvió a tener espacio solo para dos.")),
], {
 'h18_a': f"{ADA} sitting on the edge of a bed at night clutching her phone, about to speak, a lamp lit" + DRAMA,
 'h18_b': f"{ADA} holding out her phone with tears on her face, confessing, bedroom at night" + DRAMA,
 'h18_c': f"close-up of a man's hand in a navy agbada sleeve reaching for a woman's hand on a bedspread, soft lamplight" + DRAMA,
 'h18_d': f"{MAMA} standing with one hand on the head of {EMEKA} and the other on the head of {ADA}, who kneel before her in her small living room" + DRAMA,
 'h18_e': "Aaron the high priest lifting his hands to bless a kneeling husband and wife before the tabernacle at sunset" + VBIB,
 'h18_f': f"{EMEKA} and {ADA} kneeling side by side at the edge of their bed holding hands with eyes closed, praying, warm lamplight" + DRAMA,
})

HED(19, [
 ('n1', 'h19_a', 'N', ("Previously, Emeka and Ada confessed everything. And for the first time in years, they prayed together.",
                      "Précédemment, Emeka et Ada se sont tout avoué. Et pour la première fois depuis des années, ils ont prié ensemble.",
                      "Anteriormente, Emeka y Ada se lo confesaron todo. Y por primera vez en años oraron juntos.")),
 ('n2', 'h19_b', 'N', ("But confession doesn't erase the bill. On Wednesday night, two men from the lender came to the gate. Banging. Shouting Emeka's name for the whole street to hear.",
                      "Mais la confession n'efface pas la facture. Mercredi soir, deux hommes du prêteur sont venus au portail. Ils frappaient. Ils criaient le nom d'Emeka pour que toute la rue entende.",
                      "Pero la confesión no borra la deuda. El miércoles en la noche, dos hombres del prestamista llegaron al portón. Golpeando. Gritando el nombre de Emeka para que toda la calle oyera.")),
 ('e1', 'h19_c', 'E', ("Ada, take the children upstairs. I'll go out and face them.", "Ada, monte avec les enfants. Je vais sortir et leur faire face.",
                      "Ada, sube con los niños. Voy a salir a enfrentarlos.")),
 ('a1', 'h19_d', 'A', ("No. Not alone. We do this together now. Numbers ten. When the enemy oppresses you, blow the trumpet.",
                      "Non. Pas seul. On fait ça ensemble maintenant. Nombres dix. Quand l'ennemi t'opprime, sonne de la trompette.",
                      "No. Solo no. Ahora esto lo hacemos juntos. Números diez. Cuando el enemigo te oprime, toca la trompeta.")),
 ('v1', 'h19_e', 'N', 'V:Numbers 10:9'),
 ('n3', 'h19_f', 'N', ("So the whole family stood in the parlour and prayed out loud. Loud enough for the men at the gate to hear. Across town, Mama Nkechi woke up at the same moment and joined them.",
                      "Alors toute la famille s'est tenue dans le salon et a prié à voix haute. Assez fort pour que les hommes au portail entendent. À l'autre bout de la ville, Maman Nkechi s'est réveillée au même moment et s'est jointe à eux.",
                      "Así que toda la familia se paró en la sala y oró en voz alta. Tan fuerte que los hombres del portón oyeron. Al otro lado de la ciudad, Mamá Nkechi se despertó en ese mismo momento y se unió.")),
 ('n4', 'h19_g', 'N', ("The banging stopped. The men left. And the next morning, the lender called. Not to threaten. To offer a meeting.",
                      "Les coups ont cessé. Les hommes sont partis. Et le lendemain matin, le prêteur a appelé. Pas pour menacer. Pour proposer un rendez-vous.",
                      "Los golpes pararon. Los hombres se fueron. Y a la mañana siguiente llamó el prestamista. No para amenazar. Para ofrecer una reunión.")),
], {
 'h19_a': f"{EMEKA} and {ADA} sitting together at a kitchen table at dawn with coffee and a Bible, quietly hopeful" + DRAMA,
 'h19_b': "two large men banging on a metal gate of a Lagos house at night, one shouting, lit by a streetlight" + DRAMA,
 'h19_c': f"{EMEKA} standing at a living room window looking out toward the gate at night, jaw set" + DRAMA,
 'h19_d': f"{ADA} gripping her husband's arm firmly with a determined face, living room at night" + DRAMA,
 'h19_e': "Israelite priests blowing silver trumpets as the army of Israel advances at dawn" + VBIB,
 'h19_f': f"{EMEKA}, {ADA} and three teenage children standing in a circle in a living room at night, praying out loud with hands raised" + DRAMA,
 'h19_g': f"{EMEKA} holding his phone to his ear in the morning with a surprised expression, {ADA} beside him" + DRAMA,
})

HED(20, [
 ('n1', 'h20_a', 'N', ("Previously, the lender's men came to the gate. The family blew the trumpet in prayer. And the lender called to offer a meeting.",
                      "Précédemment, les hommes du prêteur sont venus au portail. La famille a sonné de la trompette dans la prière. Et le prêteur a appelé pour proposer un rendez-vous.",
                      "Anteriormente, los hombres del prestamista llegaron al portón. La familia tocó la trompeta en oración. Y el prestamista llamó para ofrecer una reunión.")),
 ('n2', 'h20_b', 'N', ("But the shouting at the gate had been heard. By Friday, Ada's sister had posted in the family WhatsApp group. Pray for my sister. Her husband has ruined them.",
                      "Mais les cris au portail avaient été entendus. Vendredi, la sœur d'Ada avait écrit dans le groupe WhatsApp de la famille : Priez pour ma sœur. Son mari les a ruinés.",
                      "Pero los gritos del portón se habían oído. Para el viernes, la hermana de Ada había escrito en el grupo de WhatsApp de la familia: Oren por mi hermana. Su esposo los arruinó.")),
 ('n3', 'h20_c', 'N', ("Forty-three people read it before lunch. In the unseen, the same thing that had lain in their bed now sat in the middle of the group chat. Feeding.",
                      "Quarante-trois personnes l'ont lu avant midi. Dans l'invisible, la même chose qui s'était couchée dans leur lit était maintenant assise au milieu du groupe. Et se nourrissait.",
                      "Cuarenta y tres personas lo leyeron antes del almuerzo. En lo invisible, la misma cosa que se había acostado en su cama ahora estaba sentada en medio del chat. Alimentándose.")),
 ('n4', 'h20_d', 'N', ("In tonight's Cover to Cover, Miriam spoke against her own brother. And God asked, Why were you not afraid to speak against my servant?",
                      "Dans le Cover to Cover de ce soir, Miriam a parlé contre son propre frère. Et Dieu a demandé : Pourquoi n'avez-vous pas craint de parler contre mon serviteur ?",
                      "En el Cover to Cover de esta noche, María habló contra su propio hermano. Y Dios preguntó: ¿Por qué no tuvieron temor de hablar contra mi siervo?")),
 ('v1', 'h20_d', 'N', 'V:Numbers 12:8'),
 ('a1', 'h20_e', 'A', ("Sister, delete it. My husband made a mistake, and he confessed it. Whatever you have to say about him, say it to God first. Then say it to me. Not to forty people.",
                      "Ma sœur, efface ça. Mon mari a fait une erreur, et il l'a confessée. Ce que tu as à dire sur lui, dis-le d'abord à Dieu. Ensuite à moi. Pas à quarante personnes.",
                      "Hermana, bórralo. Mi esposo cometió un error y lo confesó. Lo que tengas que decir de él, díselo primero a Dios. Después a mí. No a cuarenta personas.")),
 ('n5', 'h20_f', 'N', ("Emeka read his wife's reply standing in his office. He hadn't cried since his father's funeral. He cried then.",
                      "Emeka a lu la réponse de sa femme debout dans son bureau. Il n'avait pas pleuré depuis l'enterrement de son père. Il a pleuré à ce moment-là.",
                      "Emeka leyó la respuesta de su esposa de pie en su oficina. No había llorado desde el entierro de su padre. Lloró en ese momento.")),
], {
 'h20_a': f"{EMEKA} and {ADA} sitting across a desk from a lender in a small office, papers between them" + DRAMA,
 'h20_b': "close-up of a smartphone screen in a woman's hand showing a busy family group chat with many unread messages, blurred Lagos street behind" + DRAMA,
 'h20_c': "a shadowy smoke figure with ember eyes sitting cross-legged in the middle of a ring of floating glowing phone screens" + VUNSEEN,
 'h20_d': "Miriam standing outside the tabernacle, her face pale, Moses praying for her while Aaron pleads" + VBIB,
 'h20_e': f"{ADA} typing firmly on her phone at a kitchen table, jaw set, eyes wet" + DRAMA,
 'h20_f': f"{EMEKA} standing in a small office reading his phone with tears running down his face" + DRAMA,
})

HED(21, [
 ('n1', 'h21_a', 'N', ("Previously, Ada defended her husband in front of the whole family. And Emeka cried for the first time in years.",
                      "Précédemment, Ada a défendu son mari devant toute la famille. Et Emeka a pleuré pour la première fois depuis des années.",
                      "Anteriormente, Ada defendió a su esposo frente a toda la familia. Y Emeka lloró por primera vez en años.")),
 ('n2', 'h21_b', 'N', ("The meeting with the lender came. Emeka walked in expecting giants. Interest he couldn't pay. A house he might lose.",
                      "Le rendez-vous avec le prêteur est arrivé. Emeka est entré en s'attendant à des géants. Des intérêts qu'il ne pouvait pas payer. Une maison qu'il pouvait perdre.",
                      "Llegó la reunión con el prestamista. Emeka entró esperando gigantes. Intereses que no podía pagar. Una casa que podía perder.")),
 ('n3', 'h21_c', 'N', ("In the unseen, a rope ran from his ankle all the way back to the first loan he ever hid. And something at the other end had been pulling it for months.",
                      "Dans l'invisible, une corde allait de sa cheville jusqu'au tout premier prêt qu'il avait caché. Et quelque chose à l'autre bout la tirait depuis des mois.",
                      "En lo invisible, una soga iba desde su tobillo hasta el primer préstamo que escondió. Y algo en el otro extremo la había estado jalando durante meses.")),
 ('n4', 'h21_d', 'N', ("But in tonight's Cover to Cover, ten spies brought a bad report. Two did not. And God said one of them had another spirit.",
                      "Mais dans le Cover to Cover de ce soir, dix espions ont apporté un mauvais rapport. Deux non. Et Dieu a dit que l'un d'eux avait un autre esprit.",
                      "Pero en el Cover to Cover de esta noche, diez espías trajeron un mal informe. Dos no. Y Dios dijo que uno de ellos tenía otro espíritu.")),
 ('v1', 'h21_d', 'N', 'V:Numbers 14:24'),
 ('e1', 'h21_e', 'E', ("I will not run, and I will not hide anymore. Here is every number. Here is what I can pay. And here is my wife, who knows all of it.",
                      "Je ne fuirai pas, et je ne me cacherai plus. Voici tous les chiffres. Voici ce que je peux payer. Et voici ma femme, qui sait tout.",
                      "No voy a huir, y no me voy a esconder más. Aquí está cada número. Aquí está lo que puedo pagar. Y aquí está mi esposa, que lo sabe todo.")),
 ('n5', 'h21_f', 'N', ("The lender cut the interest and gave him two years. And Chidi, the son they once almost lost, sent his first paycheck home. Every naira of it.",
                      "Le prêteur a réduit les intérêts et lui a donné deux ans. Et Chidi, le fils qu'ils avaient presque perdu, a envoyé son premier salaire à la maison. Chaque naira.",
                      "El prestamista le bajó los intereses y le dio dos años. Y Chidi, el hijo que casi perdieron, mandó su primer sueldo a la casa. Cada naira.")),
 ('n6', 'h21_g', 'N', ("In the unseen, the rope snapped. And Mama Nkechi, kneeling by her lamp across town, said only one thing.",
                      "Dans l'invisible, la corde a cassé. Et Maman Nkechi, à genoux près de sa lampe à l'autre bout de la ville, n'a dit qu'une chose.",
                      "En lo invisible, la soga se rompió. Y Mamá Nkechi, de rodillas junto a su lámpara al otro lado de la ciudad, dijo solo una cosa.")),
 ('m1', 'h21_h', 'M', ("The rope is broken. Thank You, Father. It's already done.", "La corde est brisée. Merci, Père. C'est déjà fait.", "La soga se rompió. Gracias, Padre. Ya está hecho.")),
], {
 'h21_a': f"{EMEKA} and {ADA} walking together into an office building in Lagos, holding hands" + DRAMA,
 'h21_b': f"{EMEKA} sitting across from a stern lender at a desk covered in papers, a calculator and a folder, tense" + DRAMA,
 'h21_c': "a man in a navy agbada walking forward while a rope tied to his ankle stretches back into darkness, held by a shadowy smoke figure with ember eyes" + VUNSEEN,
 'h21_d': "Caleb and Joshua standing on a hill holding a huge cluster of grapes, speaking boldly to a frightened crowd of Israelites" + VBIB,
 'h21_e': f"{EMEKA} sliding a neatly organized folder across a desk with a calm steady face, {ADA} seated beside him with her hand on his shoulder" + DRAMA,
 'h21_f': f"{CHIDI} at a bank counter in Lagos sending money home, smiling proudly" + DRAMA,
 'h21_g': "a rope of black smoke snapping apart in a burst of golden light" + VUNSEEN,
 'h21_h': f"{MAMA} kneeling beside a glowing oil lamp in her small room at night, smiling with tears, hands lifted" + DRAMA,
})
