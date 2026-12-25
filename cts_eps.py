"""Called to Serve (series key cts) -- 8 episodes on the church's callings, from the Jan 17 2025 FNF post
("According to the Bible, the church has a clear mandate to serve both its members and the surrounding community").
Same realistic vertical Shorts pipeline as Wait, What Does That Mean (week-6 motion on every shot), English first.
Each episode pairs a Bible scene with a modern Detroit scene (Jade and Darius). No devil in this series.
Episode keys start at 201 so the week-6 pipeline applies. Dec 25 2026."""
from ser_eps import ep, VBIB
import ser_eps6
from wwm_eps import JADE, DARIUS, JESUS, HOME, CHURCH, VOLD, HOMEX, T

V1C = VOLD('Judea in the first century')
VJER = VOLD('Jerusalem in the first century')
VISR = VOLD('ancient Israel around 800 BC')
OUT = ", a modern-day Detroit street in daylight, cinematic film still, warm natural light, photorealistic, highly detailed, vertical 9:16 composition, no text, no logos"
END = 'Comment Received if this spoke to you'

ep('cts201', 'cts', 1, T('Go and Teach'), [
 ('n0', 'c1_a', 'N', T("Called to serve. Episode one. Go and teach.")),
 ('n1', 'c1_b', 'N', T("Before Jesus went back to the Father, He did not leave His followers a building. He left them an assignment.")),
 ('v1', 'c1_b', 'N', 'V:Matthew 28:19-20'),
 ('n2', 'c1_c', 'N', T("Go, teach, baptize, and teach again. The church was never meant to keep the good news inside four walls.")),
 ('n3', 'c1_d', 'N', T("Paul asked the question every one of us has to answer.")),
 ('v2', 'c1_d', 'N', 'V:Romans 10:14'),
 ('n4', 'c1_e', 'N', T("Somebody told you. Somebody opened the Word with you. Now it is your turn. And Paul shows how it multiplies.")),
 ('v3', 'c1_f', 'N', 'V:2 Timothy 2:2'),
 ('n5', 'c1_g', 'N', T("One teaches two. Two teach four. That is how a handful in Jerusalem reached the whole world, and how it reaches your block.")),
 ('n6', 'c1_h', 'N', T("Who taught you the Word? And who are you teaching? " + END + ", and follow for episode two, The Least of These.")),
], {
 'c1_a': f"{JADE} standing on a Detroit front porch at golden hour holding an open Bible, looking out at the neighborhood with quiet resolve" + OUT,
 'c1_b': f"{JESUS} standing on a mountainside in Galilee speaking to eleven disciples in robes gathered around him at sunrise" + V1C,
 'c1_c': "the apostles walking out of Jerusalem along a dusty road at dawn in wool robes and mantles, carrying staffs and scrolls, heading toward distant hills" + VJER,
 'c1_d': "the apostle Paul, a bearded man in a brown wool robe, writing a letter on a scroll by oil lamplight in a stone room" + V1C,
 'c1_e': f"{JADE} sitting on a park bench reading the Bible with a teenage girl beside her, both leaning over the page, warm afternoon light" + OUT,
 'c1_f': "an older apostle in a grey robe placing a rolled parchment scroll tied with a cord into the hands of a young man named Timothy in a stone courtyard, no book, no bound pages" + V1C,
 'c1_g': f"{DARIUS} leading a small Bible study around a kitchen table with four young adults, open Bibles and notebooks, warm lamp light" + HOME,
 'c1_h': f"{JADE} smiling at the camera with her Bible held to her chest on the porch at sunset" + OUT,
})

ep('cts202', 'cts', 2, T('The Least of These'), [
 ('n0', 'c2_a', 'N', T("Called to serve. Episode two. The least of these.")),
 ('n1', 'c2_b', 'N', T("God keeps a record of every kindness to the poor, and He calls it a loan to Himself.")),
 ('v1', 'c2_b', 'N', 'V:Proverbs 19:17'),
 ('n2', 'c2_c', 'N', T("James did not let the church hide behind nice words.")),
 ('v2', 'c2_c', 'N', 'V:James 2:15-16'),
 ('n3', 'c2_d', 'N', T("Be warmed and filled is not a prayer when you have the coat in your hand. And look what the first church did.")),
 ('v3', 'c2_e', 'N', 'V:Acts 4:34-35'),
 ('n4', 'c2_f', 'N', T("Nobody lacked, because the need was known and measured, and trusted people handled the giving. That is why we opened the Member Connector in the Community Covenant app. Declare a need, or offer to help.")),
 ('v4', 'c2_g', 'N', 'V:Matthew 25:40'),
 ('n5', 'c2_h', 'N', T("Who is one person you can help this week? " + END + ", and follow for episode three, Don't Do It Alone.")),
], {
 'c2_a': f"{DARIUS} handing a warm coat and a bag of groceries to an older man at a bus stop in winter, both smiling, breath visible in the cold" + OUT.replace('in daylight', 'on a snowy afternoon'),
 'c2_b': "a Hebrew farmer leaving bundles of grain at the edge of his field at harvest for a poor widow and her child to gather" + VISR,
 'c2_c': "a poorly clothed man shivering on stone steps while two well-dressed men in fine robes walk past him without stopping" + VJER,
 'c2_d': f"{JADE} wrapping a scarf around the shoulders of a young mother holding a baby outside a Detroit corner store" + OUT.replace('in daylight', 'on a cold evening'),
 'c2_e': "early believers in a stone courtyard laying coins and bundles at the feet of the apostles, who hand bread and cloth to widows in line" + VJER,
 'c2_f': f"{JADE} at her kitchen table looking at a phone screen showing a simple app page, with a list and a notebook beside her open Bible" + HOME,
 'c2_g': f"{JESUS} kneeling beside a beggar at a city gate, offering him bread, seen from behind" + V1C,
 'c2_h': f"{DARIUS} and {JADE} packing grocery boxes on a church fellowship hall table, smiling" + CHURCH,
})

ep('cts203', 'cts', 3, T("Don't Do It Alone"), [
 ('n0', 'c3_a', 'N', T("Called to serve. Episode three. Don't do it alone.")),
 ('n1', 'c3_b', 'N', T("The first believers did not just believe the same things. They did life together.")),
 ('v1', 'c3_b', 'N', 'V:Acts 2:42'),
 ('n2', 'c3_c', 'N', T("Teaching, fellowship, bread, and prayer. And Hebrews warns us what happens when we drift off by ourselves.")),
 ('v2', 'c3_c', 'N', 'V:Hebrews 10:24-25'),
 ('n3', 'c3_d', 'N', T("Provoke one another to love. Sometimes the church is the friend who calls and says, I missed you Sunday. Where are you?")),
 ('v3', 'c3_e', 'N', 'V:Ecclesiastes 4:9-10'),
 ('n4', 'c3_f', 'N', T("Woe to him that is alone when he falleth. Nobody should fall with no one there to pick them up.")),
 ('n5', 'c3_g', 'N', T("Who has God put next to you? " + END + ", and follow for episode four, Bear One Another.")),
], {
 'c3_a': f"{JADE} sitting alone in a dim apartment scrolling her phone, the room quiet and empty" + HOME,
 'c3_b': "early believers sharing bread around a low table in a lamplit stone house, laughing and praying together" + VJER,
 'c3_c': f"{DARIUS} at a church doorway greeting people as they arrive, hugging an older woman" + CHURCH,
 'c3_d': f"{JADE} answering a phone call on her couch, her face softening into a smile as she listens" + HOME,
 'c3_e': "two Hebrew travelers on a rocky path, one helping the other up after a fall, dust on their robes" + VISR,
 'c3_f': f"{DARIUS} reaching down to help {JADE} up after she slipped on an icy sidewalk, both laughing" + OUT.replace('in daylight', 'on a winter morning'),
 'c3_g': f"a small group of friends including {JADE} and {DARIUS} sitting in a circle in a living room with Bibles, laughing together" + HOME,
})

ep('cts204', 'cts', 4, T('Bear One Another'), [
 ('n0', 'c4_a', 'N', T("Called to serve. Episode four. Bear one another.")),
 ('n1', 'c4_b', 'N', T("Some loads are too heavy for one back. God never meant for you to carry them alone.")),
 ('v1', 'c4_b', 'N', 'V:Galatians 6:2'),
 ('n2', 'c4_c', 'N', T("Bearing burdens is not fixing everybody. Sometimes it is just sitting in the room.")),
 ('v2', 'c4_c', 'N', 'V:Romans 12:15'),
 ('n3', 'c4_d', 'N', T("And the comfort you received in your worst season was never meant to stop with you.")),
 ('v3', 'c4_e', 'N', 'V:2 Corinthians 1:4'),
 ('n4', 'c4_f', 'N', T("If you are carrying something heavy right now, tell somebody. Post your prayer request in Faith and Findings Forum, or use I have a need in the Community Covenant app. And if you are thinking about ending your life, call or text nine eight eight. You are not alone.")),
 ('n5', 'c4_g', 'N', T("Whose burden can you help carry? " + END + ", and follow for episode five, Plead the Widow's Cause.")),
], {
 'c4_a': f"{JADE} sitting on the edge of her bed at night with her head in her hands, a pile of unpaid bills beside her" + HOME,
 'c4_b': "two Hebrew men lifting a heavy wooden beam together onto the shoulder of a tired traveler, sharing the weight on a dusty road" + V1C,
 'c4_c': f"{DARIUS} sitting quietly beside a grieving older woman on a church pew, his hand on her shoulder" + CHURCH,
 'c4_d': f"{JADE} hugging a crying young woman in a hospital hallway" + HOMEX('hospital hallway at night'),
 'c4_e': "the apostle Paul in chains in a stone prison cell, writing on a rolled parchment scroll with a reed pen by a small window of light, peaceful face, bare wrists, no wristwatch, no bracelets, no rings, no paper sheets" + V1C,
 'c4_f': f"{JADE} on her phone typing a message at her kitchen table, a candle lit beside her open Bible" + HOME,
 'c4_g': f"{DARIUS} and {JADE} carrying boxes into a family's new apartment, the family smiling at the door" + OUT,
})

ep('cts205', 'cts', 5, T("Plead the Widow's Cause"), [
 ('n0', 'c5_a', 'N', T("Called to serve. Episode five. Plead the widow's cause.")),
 ('n1', 'c5_b', 'N', T("God does not just ask His people to feel bad about injustice. He tells them to do something.")),
 ('v1', 'c5_b', 'N', 'V:Isaiah 1:17'),
 ('n2', 'c5_c', 'N', T("Relieve the oppressed. Judge the fatherless. Plead for the widow. That means speaking up for the ones nobody listens to.")),
 ('v2', 'c5_c', 'N', 'V:Proverbs 31:8-9'),
 ('n3', 'c5_d', 'N', T("And Micah sums up the whole thing in one sentence.")),
 ('v3', 'c5_e', 'N', 'V:Micah 6:8'),
 ('n4', 'c5_f', 'N', T("Do justly, love mercy, walk humbly. Justice without mercy turns cold. Mercy without justice changes nothing. God asks for both.")),
 ('n5', 'c5_g', 'N', T("Who needs someone to speak up for them? " + END + ", and follow for episode six, Pray Without Ceasing.")),
], {
 'c5_a': f"{JADE} standing beside an older widow at a city office counter, speaking firmly for her, holding a folder of papers" + HOMEX('city government office in daylight'),
 'c5_b': "the prophet Isaiah, a bearded man in a rough wool mantle, calling out to a crowd in a stone city square" + VOLD('Jerusalem around 700 BC'),
 'c5_c': "a widow in a dark mantle with her two children standing before elders at the city gate, one elder raising his hand in her defense" + VISR,
 'c5_d': f"{DARIUS} speaking at a community meeting podium, people listening in folding chairs" + CHURCH,
 'c5_e': "the prophet Micah standing on a hillside above a village at dusk, robes blowing in the wind" + VOLD('Judah around 700 BC'),
 'c5_f': f"{JADE} kneeling to talk with a young boy outside a school, a kind and serious look on her face" + OUT,
 'c5_g': f"{JADE} and the older widow walking out of the office together smiling, the widow holding a closed folder against her chest, no visible writing" + OUT,
})

ep('cts206', 'cts', 6, T('Pray Without Ceasing'), [
 ('n0', 'c6_a', 'N', T("Called to serve. Episode six. Pray without ceasing.")),
 ('n1', 'c6_b', 'N', T("Three words. That's the whole verse.")),
 ('v1', 'c6_b', 'N', 'V:1 Thessalonians 5:17'),
 ('n2', 'c6_c', 'N', T("When Peter was locked in prison, the church did not have a plan. They had prayer.")),
 ('v2', 'c6_c', 'N', 'V:Acts 12:5'),
 ('n3', 'c6_d', 'N', T("That same night an angel woke Peter up, and the chains fell off. And James tells us prayer is still the church's work for the sick.")),
 ('v3', 'c6_e', 'N', 'V:James 5:16'),
 ('n4', 'c6_f', 'N', T("Confess, pray for one another, and be healed. That is why we ask every day in Faith and Findings Forum, who are you praying for?")),
 ('n5', 'c6_g', 'N', T("Who can we pray for with you? Drop a first name. " + END + ", and follow for episode seven, Equip the Saints.")),
], {
 'c6_a': f"{JADE} kneeling beside her bed at dawn in prayer, hands folded on an open Bible" + HOME,
 'c6_b': "an early believer woman in a blue mantle praying on a flat rooftop at sunrise over Jerusalem" + VJER,
 'c6_c': "believers kneeling in prayer by lamplight in a crowded upper room of a stone house at night" + VJER,
 'c6_d': "the apostle Peter, a bearded man in a rough robe, walking out of an open prison gate at night guided by a figure of soft golden light, broken chains on the floor" + VJER,
 'c6_e': f"{DARIUS} and two church elders praying over a sick man lying in a bed at home, hands on his shoulders" + HOME,
 'c6_f': f"{JADE} reading prayer requests on her phone and praying with her eyes closed at her kitchen table" + HOME,
 'c6_g': f"a church congregation holding hands in a circle in prayer, {JADE} among them" + CHURCH,
})

ep('cts207', 'cts', 7, T('Equip the Saints'), [
 ('n0', 'c7_a', 'N', T("Called to serve. Episode seven. Equip the saints.")),
 ('n1', 'c7_b', 'N', T("The pastor was never supposed to do all the work. The leaders are there to get the rest of us ready.")),
 ('v1', 'c7_b', 'N', 'V:Ephesians 4:11-12'),
 ('n2', 'c7_c', 'N', T("For the perfecting of the saints, for the work of the ministry. The saints do the ministry. That's you.")),
 ('v2', 'c7_d', 'N', 'V:1 Peter 4:10'),
 ('n3', 'c7_e', 'N', T("Every person received a gift. Cooking, teaching, fixing things, numbers, music, listening. A gift sitting on a shelf helps nobody.")),
 ('n4', 'c7_f', 'N', T("In the Member Connector, I want to help lets you offer your skills and job leads, so your gift can reach someone's need.")),
 ('n5', 'c7_g', 'N', T("What is your gift, and how will you use it this week? " + END + ", and follow for episode eight, A City on a Hill.")),
], {
 'c7_a': f"{DARIUS} teaching a young man how to fix a car engine in a garage, both leaning over the open hood" + HOMEX('home garage in daylight'),
 'c7_b': "the apostle Paul teaching a small group of men and women seated on a stone floor, one rolled parchment scroll in his hand, lamplight, no books, no eyeglasses, no bottles" + V1C,
 'c7_c': f"{JADE} leading a cooking class in a church kitchen for teenagers, laughing" + CHURCH,
 'c7_d': "an elderly Hebrew woman weaving cloth on a loom, teaching a young girl beside her" + V1C,
 'c7_e': "a montage-like scene of a church fellowship hall where people serve in different ways, one playing piano, one handing out plates, one tutoring a child" + CHURCH,
 'c7_f': f"{JADE} at her kitchen table looking at a phone screen with a simple app page, smiling, notebook and Bible beside her" + HOME,
 'c7_g': f"{DARIUS} shaking hands with the young man beside the fixed car, the young man proud" + HOMEX('home garage in daylight'),
})

ep('cts208', 'cts', 8, T('A City on a Hill'), [
 ('n0', 'c8_a', 'N', T("Called to serve. Episode eight. A city on a hill.")),
 ('n1', 'c8_b', 'N', T("Jesus did not say try to be a light. He said you are one.")),
 ('v1', 'c8_b', 'N', 'V:Matthew 5:14-16'),
 ('n2', 'c8_c', 'N', T("Your light is not for you. It is so people can see your good works and glorify your Father.")),
 ('v2', 'c8_d', 'N', 'V:1 Peter 2:12'),
 ('n3', 'c8_e', 'N', T("Even when they talk about us, how we live answers them. Shine where it's dark.")),
 ('v3', 'c8_f', 'N', 'V:Philippians 2:15'),
 ('n4', 'c8_g', 'N', T("Teach. Give. Gather. Carry. Speak up. Pray. Serve. Shine. That is what the church was called to be. That is what we are building together in Faith and Findings Forum and the Community Covenant app.")),
 ('n5', 'c8_h', 'N', T("Which calling is God putting on your heart? " + END + ", and share this series with someone who needs to see the church show up.")),
], {
 'c8_a': f"{JADE} standing on a hill above Detroit at dusk looking out over the city lights" + OUT.replace('a modern-day Detroit street in daylight', 'a hill overlooking Detroit at dusk'),
 'c8_b': f"{JESUS} teaching a large crowd seated on a grassy hillside by the Sea of Galilee, seen from behind" + V1C,
 'c8_c': "an ancient hilltop town glowing with oil lamps at night, seen from a valley road" + V1C,
 'c8_d': "early believers handing bread to hungry neighbors outside a stone house, curious onlookers watching" + VJER,
 'c8_e': f"{DARIUS} shoveling snow from an elderly neighbor's walkway early in the morning, porch lights glowing" + OUT.replace('in daylight', 'at dawn in winter'),
 'c8_f': f"a single lit window glowing warm in a dark row of houses at night" + OUT.replace('in daylight', 'at night'),
 'c8_g': f"{JADE}, {DARIUS} and a diverse group of church members smiling together on church steps in sunlight" + CHURCH,
 'c8_h': f"{JADE} lighting a candle in a window at night and smiling" + HOME,
})

ser_eps6.MOTION.update({
 'c2_a': 'he hands over the coat and bag, the man smiles, breath steams in the cold, snow falls',
 'c3_f': 'he pulls her up from the icy sidewalk and they both laugh, breath steams',
 'c4_b': 'the men lift the beam together onto their shoulders, dust rises',
 'c6_d': 'Peter walks out through the open gate, golden light moves ahead of him, the chains lie still',
 'c8_c': 'lamps flicker across the hilltop town, a slow push in from the valley road',
 'c8_f': 'the warm window glows, snow drifts past slowly, camera pushes in',
})
