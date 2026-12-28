/* Guided mode for Property Maintenance & Grounds (added Dec 22, 2026).
   Adds on top of index.html; nothing there is removed. The old checklist, notes, parts and sharing all still work.
   What it adds: "What's wrong?" search, a parts check, one big step at a time with above/below labels,
   pictures, read-aloud, and an "I'm stuck" button that writes the message for you. */
(function () {
  /* ---------- 1) new guides ---------- */
  var A = 'Above the sink', B = 'Below the sink';
  /* extra info per step, looked up by guide + step text: [where, picture, part it needs] */
  var X = {}, KIT = {}, ASK = {}, KW = {}, PHOTO = {};
  function add(id, t, rows) {
    X[id] = {}; t.steps = rows.map(function (r) { X[id][r[1]] = { w: r[4] || '', p: r[5] || '', need: r[6] || '' }; return [r[0], r[1], r[2] || '', r[3] || '']; });
    TPL[id] = t;
  }
  var KNOB = 'Pull knob with its long thin rod';
  add('plumb_popup', { cat: 'plumb', n: 'Sink stopper with pull knob (pop-up)', pri: 'R', ver: 1,
    tip: 'If a metal drain with a side hole is already in the sink and it is dry, leave it in. You only add the stopper and rods. No putty or tape needed.',
    parts: [KNOB, 'Pop-up stopper', 'Pivot rod with ball and nut'] }, [
    ['Get ready', 'Keep the water off and put a towel under the metal drain', '', '', B, 'base'],
    ['Drain', 'Take off the old rod', 'Turn the round nut left. Pull the rod and its old ring straight out. If a white cup sits deep in the hole, leave it there. No old rod? Skip this.', 'remove bathroom sink pivot rod', B, 'out'],
    ['Drain', 'Drop in the stopper', 'The opening at the bottom of the stem faces the back wall.', 'how to install bathroom sink pop up stopper', A, 'drop'],
    ['Drain', 'Push the short end of the rod into the side hole and through the opening in the stem', 'You caught it when moving the rod moves the stopper.', 'connect pivot rod to pop up stopper', B, 'push'],
    ['Drain', 'Slide the ring against the ball, then the nut over both', 'Turn right, hand tight. The rod should still move easily.', '', B, 'joint'],
    ['Drain', 'Test the rod', 'Long end down, stopper opens. Long end up, stopper closes.', '', B, 'test'],
    ['Knob', 'Put the flat strip on the rod', 'Bent end goes up. Order on the rod: one end of the clip, the strip, the other end of the clip.', 'attach clevis strap spring clip pop up drain', B, 'clip'],
    ['Knob', 'Drop the knob and its rod down through the hole behind the faucet', '', '', A, 'knob', KNOB],
    ['Knob', 'Run the knob’s rod through both holes in the bent end and tighten the thumb screw', '', 'connect lift rod to clevis thumb screw', B, 'screw', KNOB],
    ['Finish', 'Run the water and work the knob', 'Knob up closes the stopper. Knob down opens it. If not, move the rod to a different hole in the strip.', '', A, 'knobtest', KNOB],
    ['Finish', 'Hold a dry paper towel around the nut', 'If it stays dry, there is no leak. If it drips, turn the nut a little more.', '', B, 'leak']
  ]);
  KIT.plumb_popup = [['Stopper with the long stem', 'stopper'], ['Pivot rod with the ball', 'rod'], ['Ring and round nut', 'nut'], ['Flat strip with holes', 'strip'], ['Spring clip', 'kclip'], ['Thumb screw', 'thumb'], [KNOB, 'lift']];
  PHOTO.plumb_popup = 'the hole behind the faucet, the drain below the sink, and your parts laid out';

  add('plumb_push_drain', { cat: 'plumb', n: 'Push-type sink drain (no knob, no rod)', pri: 'R', ver: 1,
    tip: 'Use this only when the faucet has no knob and no hole for one. The whole drain comes out and a push-type drain goes in. Follow the sheet in the box if it says something different.',
    parts: ['Push-type sink drain', 'Plumber’s putty or 100% silicone (check the drain box)', 'Channel-lock pliers', 'Small bucket + rags'] }, [
    ['Take out', 'Water off, bucket under the trap', '', '', B, 'base'],
    ['Take out', 'Loosen the slip nuts and take the P-trap down', 'Hand first. Keep the washers.', 'how to remove p trap bathroom sink', B],
    ['Take out', 'Loosen the big nut under the bowl and lift the old drain out', '', 'remove bathroom sink drain', B],
    ['Put in', 'Scrape the drain hole clean and dry', '', '', A],
    ['Put in', 'Seal under the new drain’s top ring', 'Use what the box says: its own gasket, putty, or silicone. Some sinks can stain from putty.', 'install push pop up drain bathroom sink', A],
    ['Put in', 'Set the drain in, then rubber ring, washer and big nut from below', 'Hand tight plus about a quarter turn. Too tight can crack the sink.', '', B],
    ['Put in', 'Put the P-trap back with its washers', '', '', B],
    ['Finish', 'Press the stopper down to close, press again to open', '', '', A, 'pushcap'],
    ['Finish', 'Fill the sink, drain it, and check every joint with a dry paper towel', 'If you used silicone, wait the time on the tube first.', '', B]
  ]);
  KIT.plumb_push_drain = [['Push-type drain, new or from stock', 'pushd'], ['Rubber ring, washer and big nut', 'nut'], ['Putty or silicone, if the box calls for it', 'tube'], ['Channel-lock pliers', 'tool'], ['Bucket and rags', 'tool']];
  PHOTO.plumb_push_drain = 'behind the faucet and the drain below the sink';

  var sinkAsk = { q: { where: A, t: 'Look and feel behind the faucet. What is there?', pic: 'faucet',
    a: [['A knob that pulls up', { tpl: 'plumb_popup', have: [KNOB], say: 'This is the pull-knob kind. You have what you need to start.' }],
        ['A small hole, but no knob', { tpl: 'plumb_popup', miss: [KNOB], say: 'This is still the pull-knob kind. The knob and its long thin rod are missing. Look in the faucet box, stock, or the unit the other parts came from.' }],
        ['No knob and no hole', { next: 'q2' }]] },
    q2: { where: B, t: 'Does a thin rod come out of the back of the metal drain?', pic: 'base2',
    a: [['No rod, or no metal drain yet', { tpl: 'plumb_push_drain', say: 'This sink takes the push type. No knob or rod is needed.' }],
        ['Yes, there is a rod', { tpl: 'plumb_push_drain', stop: 'The drain is the rod kind, but the faucet has no place for a knob. Ask your supervisor which drain they want before you take anything apart.' }]] } };
  ASK.plumb_popup = ASK.plumb_push_drain = ASK.plumb_drain_cap = sinkAsk;

  /* added Dec 28, 2026: anti-scald mixing valve under a sink */
  add('plumb_not_hot', { cat: 'plumb', n: 'Sink water not hot enough (mixing valve)', pri: 'R', ver: 1,
    safety: 'This valve keeps people from getting burned. Stop at 110 degrees and always check with a thermometer, never your hand. Never remove or bypass the valve. If the resident burns easily or is a child, ask your supervisor for the right setting.',
    tip: 'Look for a small brass valve with a plastic cap, green on many, under the sink. It mixes cold water into the hot. These steps follow the Zurn ZW3870XLT sheet. If yours is another brand, follow its label.',
    parts: ['Thermometer', 'Small flat screwdriver', 'Small adjustable wrench', 'Bucket and rags'] }, [
    ['Check first', 'Put a bucket under the drain and look for loose or wet joints', 'Fix a loose drain before you run water.', '', B],
    ['Check first', 'Write down the temperature now, with the handle all the way hot', 'Run it 2 minutes, then hold the thermometer in the stream.', '', A],
    ['Turn it up', 'Pop the plastic cap off the valve', 'Slide a small flat screwdriver into the slot at the base of the cap and lift gently.', 'thermostatic mixing valve under sink adjust temperature', B, 'phValve'],
    ['Turn it up', 'If there is a locknut, loosen it two turns', 'Some models have one and some do not.', '', B],
    ['Turn it up', 'Turn the flat sides of the stem left (counterclockwise), a quarter turn', 'Left is hotter. Right is cooler. Don’t force it.', '', B, 'tmvturn'],
    ['Turn it up', 'Wait one minute, read the thermometer, and repeat until it reads 110', 'Too hot? Turn it right.', '', A],
    ['If it won’t get hotter', 'Turn it back to where it started, then check the hot side', 'The hot line goes to the side marked H and the cold to C. If they are switched, or no H or C shows, stop and tell your supervisor.', '', B],
    ['If it won’t get hotter', 'Shut off hot and cold, then clean the two small screens where the lines go in', 'Dirt there cuts the hot water. If it still won’t adjust, the valve needs replacing.', '', B],
    ['Finish', 'Tighten the locknut if there is one, check the temperature again, and snap the cap on', '', '', B],
    ['Finish', 'Write the before and after temperatures in the note', 'Check for drips with a dry paper towel.', '', B]
  ]);
  KIT.plumb_not_hot = [['Thermometer', 'tool'], ['Small flat screwdriver', 'tool'], ['Small adjustable wrench', 'tool'], ['Bucket and rags', 'tool']];
  PHOTO.plumb_not_hot = 'the valve under the sink, its H and C marks, and the thermometer reading';
  ASK.plumb_not_hot = { q: { where: '', t: 'Run hot water at another faucet or the tub for 2 minutes. Is it hot there?',
    a: [['Yes, only this sink is not hot', { tpl: 'plumb_not_hot', say: 'Then the valve under this sink is the likely cause.' }],
        ['No, nothing gets hot', { tpl: 'plumb_not_hot', stop: 'The problem is the water heater or the hot supply, not this sink. Leave the valve alone and tell your supervisor.' }]] } };

  /* added Dec 28, 2026: ceiling light bulbs, with photos */
  var C = 'At the ceiling', SW = 'At the switch', BX = 'At the breaker box';
  add('elec_bulb', { cat: 'elec', n: 'Ceiling light bulb: which one and how to change it', pri: 'R', ver: 1,
    safety: 'Switch off and let the bulb cool 10 minutes. Use a step stool, never a tub, toilet or counter. Burn marks, bare wires, buzzing or water in the light: stop and tell your supervisor.',
    tip: 'Match the old bulb: same base, same shape, and no more watts than the label in the light allows.',
    parts: ['Matching bulb', 'Step stool', 'Tape for the switch'] }, [
    ['Get ready', 'Turn the switch off and put tape over it', 'Wait 10 minutes for the bulb to cool.', '', SW],
    ['Take it out', 'Hold the bulb by its edge and turn it left', 'Screw kind: keep turning until it comes out. Two-pin kind: push up a little, turn left until it stops, then pull down.', 'how to change recessed ceiling light bulb', C, 'bulbout'],
    ['Match it', 'Look at the bottom of the old bulb', 'Screw base or two pins? The new one has to be the same.', '', C, 'bases'],
    ['Match it', 'Two pins: use a GU10 bulb', 'If the light is on a dimmer, get one marked dimmable. This box says non-dimmable.', '', '', 'phGu10'],
    ['Match it', 'Screw base and a wide face: use a BR30 or BR40 LED', 'Measure the face: BR30 is about 3 3/4 inches across and BR40 is about 5. In a bathroom, get one marked for damp locations.', '', '', 'bulbface'],
    ['Match it', 'Do not use an appliance bulb in the ceiling', 'It may screw in, but it is far too dim. It is for things like a fridge or range hood.', '', '', 'phAppl'],
    ['Put it in', 'Put the new bulb in and turn it right', 'Screw kind: stop when snug. Two-pin kind: push up, then turn until it stops.', '', C],
    ['Finish', 'Take the tape off and turn the switch on', 'Still dark? Try a bulb you know works, then check the breaker. If it is still dark, tell your supervisor.', '', SW],
    ['Finish', 'Write the bulb type in the note', 'So the next person brings the right one.', '']
  ]);
  KIT.elec_bulb = [['Step stool', 'tool'], ['Tape for the switch', 'tool']];
  PHOTO.elec_bulb = 'the light with the switch off, the old bulb, and the writing on its base';

  add('elec_ledtrim', { cat: 'elec', n: 'One-piece LED ceiling light: swap it', pri: 'R', ver: 1,
    safety: 'Turn the breaker off, not just the switch, and test that the light is dead. Bare wires, burn marks or no plug-in connector: stop and tell your supervisor.',
    tip: 'There is no bulb to change in this kind. The ring, cover and light are one piece.',
    parts: ['Matching LED light (measure the hole)', 'Step stool', 'Voltage tester', 'Utility knife'] }, [
    ['Power off', 'Turn the light on, then turn off breakers until it goes out', 'Dead already? Use a tester and ask for help finding the breaker.', '', BX],
    ['Power off', 'Put a note on the breaker so nobody turns it back on', '', '', BX],
    ['Take it down', 'Check that it looks like this: a flat cover joined to the ring', 'If paint or caulk seals the edge, cut around it lightly with a utility knife.', '', C, 'phLed'],
    ['Take it down', 'Hold both sides of the ring and pull straight down, slowly', 'Springs or clips hold most of them. Keep your fingers clear. Won’t pull down? Turn the whole ring left about a quarter turn. Don’t pry it.', 'how to remove LED recessed retrofit light', C, 'ledtrim'],
    ['Take it down', 'Unplug or unscrew the connector', 'Hold the light so it does not hang by the wires. Most have a plug, or a piece that screws into the old bulb socket. Wires joined with wire nuts, or bare wires? Stop and tell your supervisor.', '', C],
    ['Match it', 'Read the label on the back', 'Write down the size, watts and color number, like 2700K.', '', ''],
    ['Put it up', 'Connect the new one, tuck the wire up, and push the ring flat', 'Squeeze the springs into their slots first.', 'install LED retrofit recessed light 6 inch', C],
    ['Finish', 'Breaker on, then try the switch', '', '', BX]
  ]);
  KIT.elec_ledtrim = [['Matching LED light', 'tool'], ['Step stool', 'tool'], ['Voltage tester', 'tool']];
  PHOTO.elec_ledtrim = 'the light with the switch off, and the label on the back';
  ASK.elec_bulb = ASK.elec_ledtrim = { q: { where: C, t: 'Switch off, let it cool, then look up. What do you see?', pic: 'phCeil',
    a: [['A rounded bulb with a gap around it', { tpl: 'elec_bulb', say: 'This is a regular bulb. You can change just the bulb.' }],
        ['A flat, smooth cover joined to the ring', { tpl: 'elec_ledtrim', say: 'This is a one-piece LED. The whole light gets swapped, with the breaker off.' }],
        ['Burn marks, bare wires or water', { tpl: 'elec_bulb', stop: 'Leave the switch off and do not touch the light. Turn off the breaker if you can do it safely, and tell your supervisor now.' }]] } };

  add('door_blinds', { cat: 'door', n: 'Blinds swap / broken blinds', pri: 'R', ver: 1,
    safety: 'Use a step stool, not the window sill. Cords can strangle a child: keep them tied up high and never leave a loose loop.',
    parts: ['Blinds (write the width and drop)', 'Brackets', 'Screwdriver', 'Step stool', 'Tape measure'] }, [
    ['Get ready', 'Measure the window: width at the top, then the drop', 'Write both numbers in a note.', 'how to measure for blinds inside mount', 'At the window'],
    ['Get ready', 'Check it is the same kind: inside the frame or on the wall', '', '', 'At the window'],
    ['Take down', 'Raise the blinds all the way up and tie the cord', '', '', 'At the window', 'blind1'],
    ['Take down', 'Open the little door on each bracket and slide the top rail out', 'Hold the rail with your other hand. It drops when it comes loose.', 'how to remove blinds from box bracket', 'At the window', 'blind2'],
    ['Put up', 'Check the brackets match the new blinds and are screwed in tight', 'If they don’t match, move the brackets over too.', '', 'At the window'],
    ['Put up', 'Slide the top rail in and close both little doors', 'You should hear or feel them click.', 'how to install blinds in box bracket', 'At the window', 'blind2'],
    ['Finish', 'Raise, lower and tilt them', '', '', 'At the window'],
    ['Finish', 'Tie cords up high, and note which unit the blinds came from', 'That unit needs a set reordered.', '', 'At the window']
  ]);
  KIT.door_blinds = [['Blinds, the same width', 'blindk'], ['Brackets that match', 'bracket'], ['Step stool', 'tool'], ['Tape measure', 'tool']];
  PHOTO.door_blinds = 'the window, the brackets, and the tape measure across the top';

  add('floor_vinyl', { cat: 'other', n: 'Vinyl floor pieces: lay back down', pri: 'R', ver: 1,
    safety: 'Open a window or run the fan. Wear gloves with floor glue. Glue label rules come first.',
    parts: ['Vinyl floor glue', 'Putty knife', 'Seam roller', 'Rags', 'Utility knife'] }, [
    ['Get ready', 'Lay the pieces out dry and check they fit', 'Match the pattern and number them with tape.', 'how to repair vinyl plank floor glue down', 'On the floor'],
    ['Get ready', 'Touch the glue that is already down', 'Tacky means lay the pieces now. Hard and dry means it needs fresh glue. Wet means wait.', '', 'On the floor'],
    ['Lay it', 'Scrape up lumps, dirt and hair', 'A crumb under vinyl shows as a bump.', '', 'On the floor'],
    ['Lay it', 'Set the first piece on the straightest edge, then work out from it', 'Set it straight down. Don’t slide it.', '', 'On the floor', 'vinyl'],
    ['Lay it', 'Press and roll each piece from the middle out', '', '', 'On the floor'],
    ['Lay it', 'Wipe up glue at the seams right away', '', '', 'On the floor'],
    ['Finish', 'Put something flat and heavy on any edge that lifts', '', '', 'On the floor'],
    ['Finish', 'Tell the office when it can be walked on and get wet', 'Use the times on the glue label, and tell them before a move-in.', '', 'On the floor']
  ]);
  PHOTO.floor_vinyl = 'the whole floor and any gap or lifted edge';

  add('door_deadbolt', { cat: 'door', n: 'Deadbolt hits the frame / won’t lock', pri: 'U', ver: 1,
    safety: 'Wear eye protection with a rotary tool. Do not leave a unit that cannot lock: tell your supervisor.',
    parts: ['Screwdriver', 'Rotary tool or metal file', 'Marker', '3" hinge screws', 'Safety glasses'] }, [
    ['Find it', 'Open the door and turn the deadbolt', 'Smooth while open but tight when closed means it does not line up. Tight while open means the lock is bad.', 'deadbolt not lining up fix', 'At the door'],
    ['Find it', 'Color the end of the bolt with marker, close the door, and turn it until it touches', 'The mark on the metal plate shows which side to fix.', '', 'At the door', 'bolt'],
    ['Easy fix', 'Tighten every hinge screw, then try the lock again', 'A sagging door is the most common cause.', 'fix sagging door 3 inch hinge screw', 'At the door'],
    ['Open the plate', 'Take the metal plate off or tape the frame around it', '', '', 'At the frame'],
    ['Open the plate', 'Grind or file a little off the marked side, then test', 'Small passes. You can take more off, but you can’t put it back.', 'enlarge strike plate hole dremel', 'At the frame', 'bolt'],
    ['Finish', 'Lock and unlock five times with the key and the thumb turn', 'The door should lock without pushing or pulling it.', '', 'At the door']
  ]);
  PHOTO.door_deadbolt = 'the metal plate on the frame and the marker spot';

  /* where-labels and pictures for guides that were already here */
  X.plumb_slow_drain = {}; TPL.plumb_slow_drain.steps.forEach(function (s) { X.plumb_slow_drain[s[1]] = { w: s[0] === 'From above (easiest)' ? A : s[0] === 'If still slow' ? B : '' }; });
  var other = TPL.other_custom; delete TPL.other_custom; TPL.other_custom = other; /* keep "Something else" last */

  /* everyday words people say, so search finds the right guide */
  KW = { elec_bulb: 'bulb lightbulb ceiling light recessed can lamp out dark burned change replace gu10 br30 flood bathroom', elec_ledtrim: 'led ceiling light recessed flat round one piece disk retrofit', plumb_not_hot: 'hot water not hot enough warm lukewarm cold temperature mixing valve scald tempering sink faucet turn up', plumb_popup: 'sink stopper stick rod knob pull pop up popup drain missing piece plug lift bathroom', plumb_push_drain: 'push drain click clicker sink stopper press', plumb_drain_cap: 'drain cover grid cap missing sink', plumb_slow_drain: 'slow clog clogged hair backed up draining standing water sink', tub_stopper: 'tub bathtub toe plug stopper', plumb_leak: 'leak leaking drip dripping faucet water under sink wet', plumb_toilet: 'toilet running clogged overflow commode flush', plumb_disposal_dw: 'disposal garbage humming jammed dishwasher backs up',
    door_blinds: 'blinds blind window shade slats cord swap', floor_vinyl: 'vinyl floor flooring tile plank glue lifting', door_deadbolt: 'deadbolt dead bolt lock dremel strike plate key', door_sticks: 'door sticks rubs swollen shave tight close', door_lock: 'door latch lock window screen handle', door_weatherstrip: 'draft weatherstrip seal door',
    elec_outlet_spark: 'spark burn outlet plug smoke shock', elec_gfci: 'outlet dead no power gfci reset breaker', elec_light: 'light bulb switch fixture dark lamp', hvac_noheat: 'no heat cold furnace heater thermostat blowing cold', appl_fridge: 'fridge refrigerator freezer warm not cold', appl_dw_leak: 'dishwasher leaking not draining', appl_micro_filter: 'microwave screen filter', safe_chirp: 'smoke detector chirp chirping beep beeping carbon monoxide alarm battery', grounds_snow: 'snow ice salt shovel slippery', grounds_trash: 'trash garbage room litter dumpster debris', grounds_inspect: 'grounds walk lights gates sidewalk', walk_movein: 'move in movein walk through turn ready make ready', tools_check: 'tools supplies inventory', part_replace: 'missing broken part piece replace' };
  var FIELD = [['AC not cooling / warm air', 'ac', 'ac air conditioner conditioning not cooling warm hot condenser freon refrigerant gauges iced'], ['Furnace step-by-step (gas furnace)', 'fn', 'furnace gas igniter flame pilot inducer no heat blower limit'], ['Walk-in, cooler or freezer warm', 'rf', 'walkin walk-in cooler freezer reach-in refrigeration compressor evaporator warm gauges'], ['Thermostat and wiring', 'ts', 'thermostat wire wiring transformer capacitor contactor terminal compressor ohm']];
  var STOP = { the: 1, a: 1, an: 1, is: 1, it: 1, its: 1, in: 1, on: 1, my: 1, i: 1, to: 1, of: 1, and: 1, or: 1, for: 1, that: 1, this: 1, there: 1, not: 1, no: 1, wont: 1, isnt: 1, need: 1, needs: 1, have: 1, has: 1, 'with': 1, im: 1, unit: 1, working: 1, work: 1, fix: 1, up: 1 };
  function words(s) { return s.toLowerCase().replace(/[’']/g, '').split(/[^a-z0-9]+/).filter(function (w) { return w.length > 1 && !STOP[w]; }).map(function (w) { return w.length > 4 ? w.replace(/(ing|ed|es|s)$/, '') : w; }); }
  function score(q, name, kw, body) { var n = words(name), k = words(kw), b = words(body || ''), s = 0; q.forEach(function (w) { function hit(L) { return L.some(function (x) { return x === w || (w.length > 3 && x.indexOf(w) === 0) || (x.length > 3 && w.indexOf(x) === 0); }); } if (hit(k)) s += 4; if (hit(n)) s += 3; if (hit(b)) s += 1; }); return s; }
  function search(text) {
    var q = words(text); if (!q.length) return [];
    var L = Object.keys(TPL).filter(function (k) { return k !== 'other_custom'; }).map(function (k) { var t = TPL[k]; return { k: k, n: t.n, ic: catOf(t.cat).ic, s: score(q, t.n, KW[k] || '', t.steps.map(function (s) { return s[1]; }).join(' ')) }; });
    FIELD.forEach(function (f) { L.push({ f: f[1], n: f[0], ic: f[1] === 'rf' || f[1] === 'ac' ? '❄️' : f[1] === 'fn' ? '🔥' : '⚡', s: score(q, f[0], f[2]) }); });
    return L.filter(function (x) { return x.s > 2; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 4);
  }
  /* voice notes that say "sink stopper" or "blinds" should not become a tub or lock job */
  var oldGuess = window.guessTpl;
  window.guessTpl = function (t) { var l = t.toLowerCase(); if (/blind/.test(l)) return 'door_blinds'; if (/(water|sink|faucet|tap).*(not|isn.?t|never|won.?t|barely).*(hot|warm)|no hot water|mixing valve|lukewarm/.test(l) && !/leak/.test(l)) return 'plumb_not_hot'; if (/bulb|recessed|ceiling light/.test(l)) return 'elec_bulb'; if (/dead ?bolt/.test(l)) return 'door_deadbolt'; if (/vinyl/.test(l)) return 'floor_vinyl'; if (/stopper|pop.?up/.test(l) && !/tub/.test(l)) return 'plumb_popup'; return oldGuess(t); };

  /* ---------- 2) pictures (drawn, so they work offline) ---------- */
  var O = '#e06500', G = '#8d99a4', K = '#444';
  function ln(a, b, c, d, k, w) { return '<line x1="' + a + '" y1="' + b + '" x2="' + c + '" y2="' + d + '" stroke="' + k + '" stroke-width="' + w + '"/>'; }
  function tx(x, y, s, a) { return '<text x="' + x + '" y="' + y + '" text-anchor="' + (a || 'start') + '" fill="#111">' + s + '</text>'; }
  function ar(a, b, c, d) { var t = Math.atan2(d - b, c - a), p = function (r, u) { return (c + r * Math.cos(t + u)).toFixed(1) + ' ' + (d + r * Math.sin(t + u)).toFixed(1); }; return ln(a, b, c, d, '#d00000', 6) + '<path d="M' + p(12, 0) + 'L' + p(14, 2.4) + 'L' + p(14, -2.4) + 'Z" fill="#d00000"/>'; }
  function svg(b, h) { return '<svg viewBox="0 ' + (h ? '0 400 ' + h : '-5 400 390') + '" aria-hidden="true">' + b + '</svg>'; }
  function sink(o) {
    var P = o.p || '', hi = o.hi || '', c = function (p, k) { return hi.indexOf(p) >= 0 ? O : k; }, has = function (p) { return P.indexOf(p) >= 0; }, up = o.closed ? -1 : 1, dy = o.closed ? -60 : 0, s = '', rx = o.rx || 0, k;
    s += '<rect y="-5" width="400" height="95" fill="#e8f1fb"/><rect y="105" width="400" height="280" fill="#f8efe6"/><rect x="372" y="-5" width="28" height="390" fill="#cfcfcf"/><text transform="rotate(-90 391 250)" x="391" y="250" text-anchor="middle" style="font-size:12px" fill="#444">BACK WALL</text>';
    s += '<path d="M0 90H30Q34 162 108 162H152Q205 162 210 90H285V105H222Q214 176 152 176H108Q24 176 18 105H0Z M293 90H372V105H293Z' + (o.nohole ? ' M285 90H293V105H285Z' : '') + '" fill="#fff" stroke="#333" stroke-width="2"/><path d="M226 90V40H160V54H206V90Z" fill="#b9c3cc" stroke="#333" stroke-width="2"/>';
    s += '<rect x="96" y="176" width="68" height="16" fill="#555"/><path d="' + (o.nohole ? 'M108 158V300H152V158' : 'M108 158V300H152V252H172V218H152V158') + '" fill="#dfe5ea" stroke="#333" stroke-width="3"/><rect x="98" y="296" width="64" height="18" fill="#fff" stroke="#333" stroke-width="2"/><rect x="106" y="314" width="48" height="75" fill="#fff" stroke="#333" stroke-width="2"/>';
    if (has('s')) { k = c('s', G); s += '<g transform="translate(0 ' + ((o.closed ? 20 : 0) + (o.sy || 0)) + ')"><rect x="123" y="137" width="14" height="78" fill="#fff" stroke="' + k + '" stroke-width="3"/><circle cx="130" cy="225" r="10" fill="#fff" stroke="' + k + '" stroke-width="4"/><rect x="106" y="126" width="48" height="11" rx="4" fill="' + k + '" stroke="#333"/></g>'; }
    if (has('u')) s += '<rect x="123" y="150" width="14" height="50" fill="' + G + '"/><rect x="104" y="138" width="52" height="12" rx="5" fill="' + O + '" stroke="#333"/>';
    if (has('r')) { k = o.old ? '#8a6a50' : c('r', K); s += '<g transform="translate(' + rx + ' 0)">' + ln(128, 235 - up * 10, 318, 235 + up * 34, k, 6) + '<circle cx="172" cy="235" r="12" fill="#fff" stroke="' + k + '" stroke-width="3"/></g>'; }
    if (has('n')) s += '<g transform="translate(' + rx + ' 0)"><rect x="181" y="221" width="6" height="28" fill="#1673c8"/><rect x="187" y="214" width="14" height="42" rx="3" fill="' + c('n', G) + '" stroke="#333"/></g>';
    if (has('p')) { k = c('p', '#666'); s += '<g transform="translate(0 ' + dy + ')"><path d="M300 330V215H278V185H302" fill="none" stroke="' + k + '" stroke-width="5"/>' + [235, 250, 280, 295, 310].map(function (y) { return '<circle cx="300" cy="' + y + '" r="2.6" fill="#fff"/>'; }).join('') + '</g>'; var y = o.closed ? 205 : 265; s += '<path d="M291 ' + (y - 3) + 'Q300 ' + (y + 24) + ' 309 ' + (y + 3) + '" fill="none" stroke="#222" stroke-width="4"/>'; }
    if (has('k')) { k = c('k', '#666'); s += '<g transform="translate(0 ' + (dy + (o.ky || 0)) + ')">' + ln(289, 72, 289, 235, k, 5) + '<circle cx="289" cy="68" r="9" fill="' + k + '" stroke="#333"/></g>'; }
    if (has('w')) s += '<g transform="translate(0 ' + dy + ')">' + ln(262, 200, 286, 200, c('w', K), 6) + '<circle cx="257" cy="200" r="8" fill="' + c('w', K) + '"/></g>';
    return svg(s + (o.x || ''));
  }
  function two(a, la, b, lb) { return '<div class="g2"><figure>' + a + '<figcaption>' + la + '</figcaption></figure><figure>' + b + '<figcaption>' + lb + '</figcaption></figure></div>'; }
  var bg = '<rect width="400" height="230" fill="#f8efe6"/>';
  var win = '<rect width="400" height="230" fill="#eef3f5"/><rect x="50" y="30" width="300" height="195" fill="#d7ebf7" stroke="#333" stroke-width="3"/>';
  function ph(f, alt) { return '<img src="img/' + f + '.jpg" alt="' + alt + '" style="display:block;width:100%;height:auto">'; }
  var PIC = {
    faucet: function () { return sink({ x: '<circle cx="289" cy="90" r="30" fill="none" stroke="#d00000" stroke-width="6"/>' + tx(262, 48, 'Look here') }); },
    base: function () { return sink({ p: 'rn', old: 1 }); }, base2: function () { return sink({ nohole: 1, x: '<circle cx="180" cy="235" r="46" fill="none" stroke="#d00000" stroke-width="6"/>' + tx(236, 240, 'Look here') }); },
    out: function () { return sink({ p: 'rn', old: 1, rx: 40, x: ar(230, 205, 330, 205) }); },
    drop: function () { return sink({ p: 's', hi: 's', sy: -45, x: ar(75, 60, 75, 130) }); },
    push: function () { return sink({ p: 'sr', hi: 'r', x: ar(290, 215, 215, 215) }); },
    test: function () { return two(sink({ p: 'srn', hi: 'sr', x: ar(340, 200, 340, 255) }), 'Down is open', sink({ p: 'srn', hi: 'sr', closed: 1, x: ar(340, 275, 340, 220) }), 'Up is closed'); },
    knob: function () { return sink({ p: 'srnpk', hi: 'k', ky: -38, x: ar(325, 15, 325, 75) }); },
    screw: function () { return sink({ p: 'srnpkw', hi: 'pw', x: ar(218, 200, 238, 200) }); },
    knobtest: function () { return two(sink({ p: 'srnpkw', hi: 'sk', closed: 1 }), 'Knob up, closed', sink({ p: 'srnpkw', hi: 'sk' }), 'Knob down, open'); },
    leak: function () { return sink({ p: 'srnpkw', hi: 'n', x: '<circle cx="183" cy="235" r="38" fill="none" stroke="#d00000" stroke-width="5"/>' }); },
    pushcap: function () { return sink({ p: 'u', nohole: 1, x: ar(130, 70, 130, 122) }); },
    joint: function () { return svg(bg + '<path d="M0 20H60V75H100V150H60V215H0" fill="#dfe5ea" stroke="#333" stroke-width="3"/>' + ln(40, 112, 392, 112, K, 9) + '<circle cx="150" cy="112" r="27" fill="#fff" stroke="#333" stroke-width="3"/><rect x="205" y="80" width="17" height="64" rx="4" fill="#1673c8"/><path d="M322 62H270V74H308V150H270V162H322Z" fill="' + G + '" stroke="#333" stroke-width="2"/>' + tx(5, 45, 'Drain') + tx(150, 60, 'Ball', 'middle') + tx(213, 60, 'Ring', 'middle') + tx(298, 45, 'Nut', 'middle') + ar(262, 190, 130, 190) + tx(195, 218, 'Push together, turn right', 'middle'), 230); },
    clip: function () { return svg(bg + ln(10, 110, 375, 110, K, 10) + '<rect x="192" y="30" width="14" height="165" fill="' + G + '" stroke="#333" stroke-width="2"/><path d="M150 88V125Q150 185 200 200Q250 185 250 125V88" fill="none" stroke="' + O + '" stroke-width="8"/>' + ln(150, 110, 250, 110, K, 10) + tx(200, 22, 'Flat strip', 'middle') + tx(140, 78, 'Clip', 'end') + tx(260, 78, 'Clip') + tx(12, 145, 'Rod') + tx(12, 220, 'Order: clip, strip, clip'), 230); },
    blind1: function () { return svg(win + '<rect x="54" y="34" width="292" height="16" fill="' + G + '"/>' + [54, 60, 66, 72, 78].map(function (y) { return ln(58, y, 342, y, '#fff', 4); }).join('') + ln(320, 50, 320, 100, '#666', 3) + ar(200, 190, 200, 112), 230); },
    blind2: function () { return svg(win + '<rect x="54" y="34" width="292" height="16" fill="' + G + '"/><rect x="44" y="26" width="26" height="32" fill="' + O + '" stroke="#333"/><rect x="330" y="26" width="26" height="32" fill="' + O + '" stroke="#333"/>' + ar(57, 120, 57, 74) + ar(343, 120, 343, 74) + tx(200, 150, 'A bracket door at each end', 'middle'), 230); },
    vinyl: function () { return svg(bg + [0, 1, 2].map(function (r) { return [0, 1, 2].map(function (c) { var on = r === 0 && c === 0; return '<rect x="' + (50 + c * 100) + '" y="' + (40 + r * 50) + '" width="100" height="50" fill="' + (on ? O : '#fff') + '" stroke="#333" stroke-width="2"/>' + tx(100 + c * 100, 71 + r * 50, r * 3 + c + 1, 'middle'); }).join(''); }).join('') + tx(200, 215, 'Start at the straight edge, then work out', 'middle'), 230); },
    phGu10: function () { return ph('gu10', 'Box of GU10 bulbs. The drawing shows two pins.'); },
    phAppl: function () { return ph('appl25', 'Two boxes of 25 watt appliance bulbs'); },
    phLed: function () { return ph('ledlight', 'One-piece LED ceiling light, turned off'); },
    phCeil: function () { return ph('ceiling', 'Two round lights set into a ceiling'); },
    phValve: function () { return ph('valve', 'Brass mixing valve with a green cap under a sink') + PIC.tmvcap(); },
    bases: function () { return svg(bg + '<path d="M50 40H170L140 105H80Z" fill="#fff" stroke="#333" stroke-width="3"/><rect x="88" y="105" width="44" height="50" fill="' + G + '" stroke="#333" stroke-width="2"/>' + ln(88, 120, 132, 114, K, 3) + ln(88, 134, 132, 128, K, 3) + ln(88, 148, 132, 142, K, 3) + '<path d="M230 40H350L320 105H260Z" fill="#fff" stroke="#333" stroke-width="3"/><rect x="262" y="105" width="56" height="28" fill="#fff" stroke="#333" stroke-width="2"/><rect x="270" y="133" width="12" height="24" fill="' + O + '" stroke="#333"/><rect x="298" y="133" width="12" height="24" fill="' + O + '" stroke="#333"/>' + tx(110, 192, 'Screw base', 'middle') + tx(290, 192, 'Two pins, GU10', 'middle'), 230); },
    bulbface: function () { return svg(bg + '<circle cx="115" cy="95" r="56" fill="#fffbe6" stroke="#333" stroke-width="3"/><circle cx="285" cy="95" r="75" fill="#fffbe6" stroke="#333" stroke-width="3"/>' + tx(115, 92, 'BR30', 'middle') + tx(115, 114, '3 3/4 in', 'middle') + tx(285, 92, 'BR40', 'middle') + tx(285, 114, '5 in', 'middle') + tx(200, 205, 'Measure straight across the face', 'middle'), 230); },
    bulbout: function () { return svg('<rect width="400" height="230" fill="#f8efe6"/><path d="M0 0H400V60H290V30H110V60H0Z" fill="#cfcfcf" stroke="#333" stroke-width="2"/><rect x="182" y="30" width="36" height="24" fill="' + G + '" stroke="#333"/><path d="M182 54H218L258 105Q200 135 142 105Z" fill="#fffbe6" stroke="#333" stroke-width="3"/><path d="M265 135Q200 175 135 135" fill="none" stroke="#d00000" stroke-width="6"/>' + ar(145, 142, 122, 124) + tx(200, 192, 'From below, turn left to loosen', 'middle') + tx(20, 48, 'Ceiling'), 230); },
    ledtrim: function () { return svg('<rect width="400" height="230" fill="#f8efe6"/><path d="M0 0H400V50H300V10H100V50H0Z" fill="#cfcfcf" stroke="#333" stroke-width="2"/><rect x="90" y="92" width="220" height="16" rx="6" fill="#fff" stroke="#333" stroke-width="3"/><path d="M140 92L120 40M260 92L280 40" stroke="' + O + '" stroke-width="5" fill="none"/>' + ln(200, 92, 200, 12, K, 4) + tx(208, 60, 'Plug') + tx(108, 74, 'Spring', 'end') + ar(130, 118, 130, 160) + ar(270, 118, 270, 160) + tx(200, 200, 'Pull straight down, both sides', 'middle'), 230); },
    tmvcap: function () { return svg(bg + '<rect x="172" y="50" width="56" height="50" fill="#c79a5b" stroke="#333" stroke-width="2"/><rect x="110" y="96" width="180" height="40" fill="#c79a5b" stroke="#333" stroke-width="2"/><rect x="168" y="136" width="64" height="40" rx="6" fill="#0a8f4a" stroke="#333" stroke-width="2"/>' + tx(100, 122, 'Hot, H', 'end') + tx(300, 122, 'Cold, C') + tx(200, 36, 'To the faucet', 'middle') + ar(320, 190, 246, 160) + tx(200, 214, 'Pop this cap off', 'middle'), 230); },
    tmvturn: function () { return svg(bg + '<circle cx="200" cy="112" r="50" fill="#c79a5b" stroke="#333" stroke-width="2"/><rect x="180" y="82" width="40" height="60" fill="' + G + '" stroke="#333" stroke-width="3"/><path d="M262 78A72 72 0 0 0 150 60" fill="none" stroke="#d00000" stroke-width="6"/>' + ar(152, 58, 134, 82) + tx(70, 118, 'Left: hotter', 'middle') + tx(330, 118, 'Right: cooler', 'middle') + tx(200, 206, 'Facing the end of the stem', 'middle'), 230); },
    bolt: function () { return svg(bg + '<rect x="0" y="0" width="190" height="230" fill="#c9b199"/><rect x="212" y="0" width="188" height="230" fill="#e6dccf"/><rect x="100" y="92" width="112" height="36" fill="' + G + '" stroke="#333" stroke-width="2"/><path d="M212 40H226V102H212Z M212 142H226V190H212Z" fill="#666"/><rect x="212" y="92" width="14" height="10" fill="' + O + '"/>' + tx(95, 30, 'Door', 'middle') + tx(310, 30, 'Frame', 'middle') + tx(150, 82, 'Bolt', 'middle') + ar(300, 97, 244, 97) + tx(308, 102, 'Rubs here') + tx(240, 180, 'Metal plate'), 230); }
  };
  function ico(k) { var s = { stopper: '<rect x="14" y="8" width="36" height="8" rx="3" fill="#8d99a4"/><rect x="27" y="16" width="10" height="28" fill="#fff" stroke="#8d99a4" stroke-width="2"/><circle cx="32" cy="51" r="6" fill="#fff" stroke="#8d99a4" stroke-width="3"/>', rod: ln(8, 14, 56, 50, K, 5) + '<circle cx="22" cy="25" r="8" fill="#fff" stroke="#444" stroke-width="2"/>', nut: '<circle cx="32" cy="32" r="21" fill="#8d99a4"/><circle cx="32" cy="32" r="14" fill="#1673c8"/><circle cx="32" cy="32" r="9" fill="#fff"/>', strip: '<path d="M36 58V22H22V8H40" fill="none" stroke="#666" stroke-width="5"/><circle cx="36" cy="34" r="2" fill="#fff"/><circle cx="36" cy="44" r="2" fill="#fff"/>', kclip: '<rect x="22" y="6" width="18" height="52" rx="9" fill="#666"/><circle cx="31" cy="16" r="4" fill="#fff"/><circle cx="31" cy="48" r="4" fill="#fff"/>', thumb: '<circle cx="20" cy="32" r="13" fill="#8d99a4"/><rect x="32" y="27" width="24" height="10" fill="#666"/>', lift: '<circle cx="32" cy="11" r="8" fill="#e06500"/>' + ln(32, 18, 32, 60, '#e06500', 4), pushd: '<rect x="12" y="8" width="40" height="8" rx="4" fill="#8d99a4"/><rect x="22" y="18" width="20" height="40" fill="#dfe5ea" stroke="#333"/>', tube: '<path d="M30 4h4l2 12h-8z" fill="#666"/><rect x="22" y="16" width="20" height="42" rx="3" fill="#8d99a4"/>', blindk: [12, 22, 32, 42, 52].map(function (y) { return ln(8, y, 56, y, '#8d99a4', 5); }).join(''), bracket: '<path d="M14 14H50V50H14Z" fill="none" stroke="#666" stroke-width="7"/>' }[k]; return s ? '<svg viewBox="0 0 64 64" aria-hidden="true">' + s + '</svg>' : '<span>🧰</span>'; }

  /* ---------- 3) look ---------- */
  document.head.insertAdjacentHTML('beforeend', '<style>' +
    '#gd{position:fixed;inset:0;z-index:70;background:var(--bg);display:flex;flex-direction:column;font-size:19px}' +
    '#gd .top{background:var(--brand);color:#fff;padding:calc(8px + env(safe-area-inset-top)) 12px 10px;display:flex;gap:10px;align-items:center}#gd .top b{flex:1;font-size:1rem;line-height:1.2}' +
    '#gd .prog{height:8px;background:var(--soft)}#gd .prog i{display:block;height:100%;background:var(--good)}' +
    '#gd .mid{flex:1;overflow:auto;padding:14px max(14px,calc((100vw - 620px)/2))}' +
    '#gd .bot{background:#fff;border-top:1px solid var(--line);padding:10px max(12px,calc((100vw - 620px)/2)) calc(10px + env(safe-area-inset-bottom));display:grid;gap:8px}' +
    '#gd .bot .r{display:flex;gap:8px}#gd .bot .r>*{flex:1}' +
    '#gd .xl{min-height:58px;font-size:1.15rem}#gd h2{font-size:1.5rem;line-height:1.25;margin:10px 0 6px}#gd p{margin:0 0 12px}' +
    '#gd .loc{display:inline-block;color:#fff;font-weight:700;border-radius:8px;padding:6px 12px;background:#444}#gd .loc.up{background:#0b4f9e}#gd .loc.dn{background:#8a3b00}' +
    '#gd .n{color:var(--muted);font-weight:600;font-size:.95rem;margin-left:8px}' +
    '#gd .pic{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;margin:4px 0 12px}#gd svg{display:block;width:100%;max-height:42vh}#gd svg text{font:600 16px system-ui,sans-serif}' +
    '#gd .g2{display:flex}#gd figure{margin:0;flex:1}#gd figcaption{text-align:center;font-weight:700;font-size:.95rem;padding:6px}' +
    '#gd .opt{display:block;width:100%;text-align:left;background:#fff;border:2px solid var(--brand2);border-radius:14px;padding:16px;margin:0 0 10px;font:inherit;font-weight:600;color:var(--ink);cursor:pointer}' +
    '#gd .kit{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 10px;margin:0 0 8px}#gd .kit .i{width:46px;flex:none;text-align:center;font-size:1.7rem}#gd .kit .i svg{width:46px;height:46px}#gd .kit .t{flex:1;font-size:1rem;line-height:1.25}' +
    '#gd .kit button{border:2px solid var(--line);background:#fff;border-radius:10px;padding:10px;font:inherit;font-size:.9rem;font-weight:700;color:var(--ink)}#gd .kit button.y{background:var(--good);border-color:var(--good);color:#fff}#gd .kit button.m{background:var(--bad);border-color:var(--bad);color:#fff}' +
    '#gd .lk{color:#b3261e;font-weight:700;text-decoration:none;display:inline-block;padding:8px 0}#gd textarea{min-height:150px}' +
    'body:has(#gd) .cyn-bell{display:none}.fixbox{background:var(--brand);color:#fff;border:0}.fixbox label{color:#fff;font-size:1.15rem;margin:0 0 8px;font-weight:700}.fixbox input{color:var(--ink)}.fixbox .opt2{display:flex;gap:10px;align-items:center;width:100%;text-align:left;background:#fff;color:var(--ink);border:0;border-radius:12px;padding:14px;margin-top:8px;font:inherit;font-weight:700;cursor:pointer;text-decoration:none}' +
    '</style>');

  /* ---------- 4) read aloud ---------- */
  var synth = window.speechSynthesis, canSay = !!(synth && window.SpeechSynthesisUtterance);
  var auto = localStorage.getItem('pmg_read') === '1';
  function say(t) { if (!canSay) return; synth.cancel(); var u = new SpeechSynthesisUtterance(t); u.lang = 'en-US'; u.rate = .95; synth.speak(u); }
  function hush() { if (canSay) synth.cancel(); }

  /* ---------- 5) the guide ---------- */
  var S = null, lock = null;
  function info(o, s) { return (X[o.tpl] && X[o.tpl][s.t]) || {}; }
  function locOf(o, s) { return info(o, s).w || ''; }
  function keep() { if (!S.o.demo) save(); }
  function log(x) { S.o.log.push({ at: now(), x: x }); }
  function start(o, from) {
    S = { o: o, v: '', i: 0, back: from };
    if (!document.getElementById('gd')) document.body.insertAdjacentHTML('beforeend', '<div id="gd" role="dialog" aria-modal="true"></div>');
    document.body.style.overflow = 'hidden';
    if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (l) { lock = l; }).catch(function () {});
    if (o.status === 'open') { o.status = 'prog'; keep(); }
    var begun = o.steps.some(function (s) { return s.st; });
    if (!begun && ASK[o.tpl] && !o.gAsk) ask('q'); else if (!begun && !o.gKit) kit(); else next();
  }
  function stop() { hush(); if (lock) { lock.release().catch(function () {}); lock = null; } $('gd').remove(); document.body.style.overflow = ''; var o = S.o; S = null; if (o.demo) show('howto'); else openOrder(o.id); }
  function frame(mid, bot, read, pct) {
    hush(); S.read = read;
    $('gd').innerHTML = '<div class="top"><button class="hbtn" id="gX">✕ Close</button><b>' + esc(S.o.title) + (S.o.demo ? '<br><small>Practice, nothing is saved</small>' : '') + '</b>' + (canSay ? '<button class="hbtn" id="gA" aria-pressed="' + auto + '">' + (auto ? '🔊 Reading on' : '🔈 Reading off') + '</button>' : '') + '</div><div class="prog"><i style="width:' + (pct || 0) + '%"></i></div><div class="mid">' + mid + '</div><div class="bot">' + bot + '</div>';
    $('gX').onclick = stop;
    if (canSay) $('gA').onclick = function () { auto = !auto; localStorage.setItem('pmg_read', auto ? '1' : '0'); this.textContent = auto ? '🔊 Reading on' : '🔈 Reading off'; this.setAttribute('aria-pressed', auto); if (auto) say(S.read); else hush(); };
    if ($('gR')) $('gR').onclick = function () { say(S.read); };
    if (auto) say(read);
  }
  function badge(w) { return w ? '<span class="loc' + (/^Above/.test(w) ? ' up' : /^Below/.test(w) ? ' dn' : '') + '">' + (/^Above/.test(w) ? '⬆ ' : /^Below/.test(w) ? '⬇ ' : '📍 ') + esc(w) + '</span>' : ''; }
  var readBtn = canSay ? '<button class="btn ghost" id="gR">🔊 Read it</button>' : '';

  function ask(k) {
    var q = ASK[S.o.tpl][k];
    frame(badge(q.where) + '<h2>' + esc(q.t) + '</h2>' + (q.pic ? '<div class="pic">' + PIC[q.pic]() + '</div>' : '') + q.a.map(function (a, i) { return '<button class="opt" data-i="' + i + '">' + esc(a[0]) + '</button>'; }).join(''),
      '<div class="r">' + readBtn + '<button class="btn ghost" id="gN">Not sure, skip</button></div>',
      'First, a quick check. ' + q.where + '. ' + q.t + ' Choose one. ' + q.a.map(function (a) { return a[0]; }).join('. Or, '));
    $('gN').onclick = function () { S.o.gAsk = 1; keep(); kit(); };
    $('gd').querySelectorAll('.opt').forEach(function (b) { b.onclick = function () { var r = q.a[+b.dataset.i][1]; log(q.t + ' → ' + q.a[+b.dataset.i][0]); if (r.next) { keep(); ask(r.next); return; } answer(r); }; });
  }
  function setTpl(o, id) {
    if (o.tpl === id) return; var t = TPL[id], old = TPL[o.tpl];
    if (old && o.title === old.n) o.title = t.n;
    var rows = t.steps.map(function (s) { return { g: s[0], t: s[1], h: s[2], v: s[3], st: '', at: '', n: '' }; });
    var kept = o.steps.filter(function (s) { return s.st || s.n || s.g === 'My steps' || s.g === 'To finish'; });
    o.steps = kept.concat(rows); o.tpl = id; o.cat = t.cat; o.tplv = t.ver || 1; o.log.push({ at: now(), x: 'Guide set to: ' + t.n });
  }
  function part(o, x) { for (var i = 0; i < o.parts.length; i++) if (o.parts[i].x === x) return o.parts[i]; return null; }
  function setPart(o, x, have) { var p = part(o, x); if (have) { if (p && !p.got) { p.got = now(); o.log.push({ at: now(), x: 'Got: ' + x }); } } else if (!p) { o.parts.push({ x: x, at: now() }); o.log.push({ at: now(), x: 'Missing: ' + x }); } else if (p.got) { p.got = ''; o.log.push({ at: now(), x: 'Still need: ' + x }); } }
  function answer(r) {
    var o = S.o; setTpl(o, r.tpl); o.gAsk = 1; o.gHave = o.gHave || {};
    (r.have || []).forEach(function (x) { o.gHave[x] = 1; }); (r.miss || []).forEach(function (x) { o.gHave[x] = 0; setPart(o, x, false); }); keep();
    if (r.stop) { frame('<h2>🛑 Ask before you start</h2><p>' + esc(r.stop) + '</p>', '<button class="btn warn xl" id="gM">💬 Write the message for me</button><button class="btn ghost" id="gC">I already have the OK, keep going</button>', 'Ask before you start. ' + r.stop); $('gM').onclick = function () { message(r.stop, kit); }; $('gC').onclick = kit; return; }
    frame('<h2>' + esc(TPL[r.tpl].n) + '</h2><p>' + esc(r.say) + '</p>', '<button class="btn good xl" id="gC">Next: check my parts</button>' + readBtn, r.say); $('gC').onclick = kit;
  }

  function kit() {
    var o = S.o, t = TPL[o.tpl] || {}, L = KIT[o.tpl], h = '', rd;
    o.gHave = o.gHave || {};
    if (t.safety) h += '<div class="safety"><b>⚠ Safety first</b>' + esc(t.safety) + '</div>';
    if (t.tip) h += '<div class="tipbox">💡 ' + esc(t.tip) + '</div>';
    rd = (t.safety ? 'Safety first. ' + t.safety + ' ' : '') + (t.tip || '');
    if (L) { h = '<h2>Do you have these?</h2>' + L.map(function (k, i) { var v = o.gHave[k[0]]; return '<div class="kit"><div class="i">' + ico(k[1]) + '</div><div class="t">' + esc(k[0]) + '</div><button data-i="' + i + '" data-v="1" class="' + (v === 1 ? 'y' : '') + '">Have</button><button data-i="' + i + '" data-v="0" class="' + (v === 0 ? 'm' : '') + '">Missing</button></div>'; }).join('') + h;
      rd = 'Check your parts. ' + L.map(function (k) { return k[0]; }).join('. ') + '. ' + rd; }
    else if (t.parts) { h += '<h2>You may need</h2><p>' + t.parts.map(esc).join(' · ') + '</p>'; rd += ' You may need: ' + t.parts.join(', ') + '.'; }
    if (!h) { o.gKit = 1; keep(); next(); return; }
    var sc = $('gd').querySelector('.mid'), y = sc ? sc.scrollTop : 0, again = S.v === 'kit'; S.v = 'kit';
    var was = auto; if (again) auto = false;
    frame(h, '<button class="btn good xl" id="gC">' + (L ? 'Start the steps' : 'Start') + ' ›</button><div class="r">' + (L ? '<button class="btn ghost" id="gAll">I have everything</button>' : '') + readBtn + '</div>', rd);
    auto = was; if (again) { $('gd').querySelector('.mid').scrollTop = y; }
    if ($('gA')) $('gA').textContent = auto ? '🔊 Reading on' : '🔈 Reading off';
    $('gd').querySelectorAll('.kit button').forEach(function (b) { b.onclick = function () { var x = L[+b.dataset.i][0]; o.gHave[x] = +b.dataset.v; setPart(o, x, b.dataset.v === '1'); keep(); kit(); }; });
    if ($('gAll')) $('gAll').onclick = function () { L.forEach(function (k) { o.gHave[k[0]] = 1; setPart(o, k[0], true); }); keep(); kit(); };
    $('gC').onclick = function () { S.v = ''; o.gKit = 1; keep(); next(); };
  }

  function next() { var o = S.o; for (var i = 0; i < o.steps.length; i++) if (!o.steps[i].st) { S.i = i; step(); return; } finish(); }
  function step() {
    var o = S.o, s = o.steps[S.i], f = info(o, s), w = locOf(o, s), v = o.demo ? (s.v ? yt(s.v) : '') : vidFor(o, S.i), n = o.steps.length;
    var walk = o.cat === 'walk' || o.cat === 'tools' || o.tpl === 'grounds_inspect'; S.v = 'step';
    var p = f.need && part(o, f.need); if (p && !p.got) { waiting(f.need); return; }
    var say1 = 'Step ' + (S.i + 1) + ' of ' + n + '. ' + (w ? w + '. ' : '') + s.t + '. ' + (s.h || '');
    frame(badge(w || (s.g && s.g !== 'My steps' ? s.g : '')) + '<span class="n">Step ' + (S.i + 1) + ' of ' + n + '</span><h2>' + esc(s.t) + '</h2>' + (s.h ? '<p>' + esc(s.h) + '</p>' : '') + (f.p && PIC[f.p] ? '<div class="pic">' + PIC[f.p]() + '</div>' : '') + (s.n ? '<div class="stnote">' + esc(s.n) + '</div>' : '') + (s.st ? '<div class="meta">Already marked: ' + (s.st === 'ok' ? 'done' : s.st === 'fail' ? 'needs work' : 'skipped') + '</div>' : '') + (v ? '<a class="lk" target="_blank" rel="noopener" href="' + esc(v) + '">▶ Watch a video of this step</a>' : ''),
      '<button class="btn good xl" id="gD">' + (walk ? '✅ Good, next' : '✅ Done, next') + '</button><div class="r">' + (walk ? '<button class="btn bad" id="gF">✗ Problem</button>' : '<button class="btn warn" id="gS">✋ I’m stuck</button>') + readBtn + '</div><div class="r"><button class="btn ghost sm" id="gP"' + (S.i ? '' : ' disabled') + '>‹ Back</button>' + (walk ? '<button class="btn ghost sm" id="gS">✋ Ask</button>' : '') + '<button class="btn ghost sm" id="gK">Skip</button></div>', say1, Math.round(S.i * 100 / n));
    function mark1(st) { s.st = st; s.at = now(); if (st === 'ok') log('✓ ' + s.t); keep(); fwd(); }
    $('gD').onclick = function () { mark1('ok'); }; $('gK').onclick = function () { mark1('na'); };
    $('gP').onclick = function () { S.i--; step(); }; $('gS').onclick = stuck;
    if ($('gF')) $('gF').onclick = problem;
  }
  function fwd() { if (S.i < S.o.steps.length - 1) { S.i++; step(); } else if (S.o.steps.some(function (s) { return !s.st; })) next(); else finish(); }
  function waiting(x) {
    var o = S.o;
    frame('<h2>🧰 This step needs a part</h2><p>' + esc(x) + '</p><p>Everything before this is done. Leave the sink so it drains, and check for drips before you go.</p>'.replace('Leave the sink so it drains, and check for drips before you go.', o.cat === 'plumb' ? 'Leave the drain open and check for drips before you go.' : 'Leave the area safe before you go.'),
      '<button class="btn good xl" id="g1">I have it now</button><button class="btn warn" id="g2">💬 Message ' + esc(o.demo ? 'supervisor' : db.sup || 'supervisor') + ' about it</button><div class="r"><button class="btn ghost" id="g3">Come back later</button><button class="btn ghost" id="gP">‹ Back</button></div>', 'This step needs a part. ' + x + '.', Math.round(S.i * 100 / o.steps.length));
    $('g1').onclick = function () { o.gHave = o.gHave || {}; o.gHave[x] = 1; setPart(o, x, true); if (o.status === 'wait' && o.parts.every(function (y) { return y.got; })) o.status = 'prog'; keep(); step(); };
    $('g2').onclick = function () { message('This part is missing: ' + x + '. Do you know where it is, or is there one in stock?', function () { waiting(x); }); };
    $('g3').onclick = function () { o.status = 'wait'; log('Waiting for: ' + x); keep(); stop(); }; $('gP').onclick = function () { if (S.i) { S.i--; step(); } };
  }
  function problem() {
    var o = S.o, s = o.steps[S.i];
    frame('<h2>What is wrong?</h2><p>' + esc(s.t) + '</p><div class="inrow"><input id="gW" placeholder="Talk or type"><button class="mic" data-mic="gW" aria-label="Talk">🎤</button></div>', '<button class="btn bad xl" id="g1">Save and make a work order</button><div class="r"><button class="btn ghost" id="g2">Save only</button><button class="btn ghost" id="g3">Cancel</button></div>', 'What is wrong?', Math.round(S.i * 100 / o.steps.length)); bindMics($('gd'));
    function sv(mk) { s.st = 'fail'; s.at = now(); s.n = $('gW').value.trim(); log('✗ ' + s.t + (s.n ? ' — ' + s.n : '')); if (mk && !o.demo) { var no = makeOrder({ prof: o.prof, unit: db.key[o.code] || '', tpl: guessTpl(s.n || s.t), pri: 'U', note: 'From ' + o.code + ': ' + s.t + (s.n ? ' — ' + s.n : '') }); log('Made ' + no.code + ' for: ' + s.t); toast('Made ' + no.code); } keep(); fwd(); }
    $('g1').onclick = function () { sv(true); }; $('g2').onclick = function () { sv(false); }; $('g3').onclick = step;
  }
  function stuck() {
    var s = S.o.steps[S.i];
    frame('<h2>What’s happening?</h2>' + [['part', '🧰 A part is missing or broken'], ['look', '🤔 Mine doesn’t look like this'], ['work', '💧 I did it, but it leaks or doesn’t work'], ['safe', '🛑 This doesn’t feel safe']].map(function (x) { return '<button class="opt" data-k="' + x[0] + '">' + x[1] + '</button>'; }).join(''), '<button class="btn ghost xl" id="gC">‹ Back to the step</button>', 'What is happening? A part is missing or broken. Mine does not look like this. I did it but it leaks or does not work. Or, this does not feel safe.', Math.round(S.i * 100 / S.o.steps.length));
    $('gC').onclick = step;
    $('gd').querySelectorAll('.opt').forEach(function (b) { b.onclick = function () { var k = b.dataset.k; if (k === 'part') return missing();
      message({ look: 'What I have doesn’t match this step.', work: 'I did this step, but it leaks or doesn’t work.', safe: 'I stopped because this doesn’t look safe.' }[k], step, k === 'safe'); }; });
  }
  function missing() {
    var o = S.o, L = (KIT[o.tpl] || []).map(function (k) { return k[0]; }); if (!L.length) L = needsFor(o);
    frame('<h2>Which part?</h2>' + L.map(function (x, i) { return '<button class="opt" data-i="' + i + '">' + esc(x) + '</button>'; }).join('') + '<label>Something else</label><div class="inrow"><input id="gW" placeholder="Talk or type"><button class="mic" data-mic="gW" aria-label="Talk">🎤</button></div>', '<div class="r"><button class="btn" id="g1">Use what I typed</button><button class="btn ghost" id="gC">‹ Back</button></div>', 'Which part?'); bindMics($('gd'));
    function go(x) { o.gHave = o.gHave || {}; o.gHave[x] = 0; setPart(o, x, false); keep(); message('This part is missing: ' + x + '. Do you know where it is, or is there one in stock?', step); }
    $('gd').querySelectorAll('.opt').forEach(function (b) { b.onclick = function () { go(L[+b.dataset.i]); }; });
    $('g1').onclick = function () { var v = $('gW').value.trim(); if (v) go(v); else toast('Type or say the part'); }; $('gC').onclick = stuck;
  }
  var shot = null;
  function message(why, back, safe) {
    var o = S.o, P = null, s = o.steps[S.i]; db.profiles.forEach(function (x) { if (x.id === o.prof) P = x; }); shot = null;
    var sup = (P && P.sup) || db.sup, begun = S.v === 'step' || o.steps.some(function (x) { return x.st; });
    var m = 'Hi' + (sup ? ' ' + sup : '') + ', I’m working on ' + (P && P.shareUnit && db.key[o.code] ? 'unit ' + db.key[o.code] + ', ' : '') + (o.demo ? '' : o.code + ', ') + o.title.toLowerCase() + '. ' + why + (begun && s ? ' I’m on this step: ' + (locOf(o, s) ? locOf(o, s).toLowerCase() + ', ' : '') + s.t.charAt(0).toLowerCase() + s.t.slice(1) + '.' : '') + ' What would you like me to do?';
    var ph = PHOTO[o.tpl] || 'the whole area, a close-up of the problem, and any label or model number';
    frame((safe ? '<div class="safety"><b>Stop here</b>Turn off the water or power if you can do it safely, and keep people away.</div>' : '') + '<h2>Your message</h2><textarea id="gT">' + esc(m) + '</textarea><p style="margin-top:12px"><b>Send photos of:</b> ' + esc(ph) + '.</p><label class="btn ghost" style="display:inline-block;color:var(--brand)">📷 <span id="gPn">Add a photo</span><input type="file" accept="image/*" id="gF1" class="hidden" multiple></label>',
      '<button class="btn xl" id="g1">📤 Send</button><div class="r"><button class="btn ghost" id="g2">Copy</button>' + readBtn + '<button class="btn ghost" id="gC">‹ Back</button></div>', (safe ? 'Stop here. ' : '') + 'Your message. ' + m + ' Send photos of ' + ph + '.');
    $('gF1').onchange = function (e) { shot = Array.prototype.slice.call(e.target.files); $('gPn').textContent = shot.length + ' photo' + (shot.length === 1 ? '' : 's') + ' added'; };
    function note() { log('Asked ' + (sup || 'supervisor') + ': ' + why); keep(); }
    $('g1').onclick = function () { var d = { text: $('gT').value }; if (shot && shot.length && navigator.canShare && navigator.canShare({ files: shot })) d.files = shot; if (navigator.share) navigator.share(d).then(note).catch(function () {}); else { copy(d.text); note(); } };
    $('g2').onclick = function () { copy($('gT').value); note(); }; $('gC').onclick = back;
  }
  function finish() {
    var o = S.o, bad = o.steps.filter(function (s) { return s.st === 'fail'; }).length, need = o.parts.filter(function (p) { return !p.got; }); S.v = 'end';
    var m = (bad ? bad + ' thing' + (bad > 1 ? 's' : '') + ' still need work. ' : '') + (need.length ? 'Still need: ' + need.map(function (p) { return p.x; }).join(', ') + '.' : '');
    frame('<h2>' + (bad || need.length ? '📝 Steps finished' : '✅ All steps done') + '</h2><p>' + esc(m || 'Take a photo of the finished work, clean up, and close the work order.') + '</p>', (o.demo ? '' : '<button class="btn good xl" id="g1">✅ Close work order</button><button class="btn ghost" id="g2">📤 Send an update</button>') + '<div class="r"><button class="btn ghost" id="gP">‹ Back</button><button class="btn ghost" id="g3">' + (o.demo ? 'Finish practice' : 'Go to the work order') + '</button></div>', 'All steps are marked. ' + m, 100);
    if ($('g1')) $('g1').onclick = function () { stop(); closeSheet(o); };
    if ($('g2')) $('g2').onclick = function () { var t = summary(o, false); if (navigator.share) navigator.share({ text: t }).catch(function () {}); else copy(t); };
    $('g3').onclick = stop; $('gP').onclick = function () { S.i = o.steps.length - 1; step(); };
  }
  function demo(id) { var t = TPL[id]; start({ demo: 1, id: 'demo', code: 'PRACTICE', tpl: id, cat: t.cat, title: t.n, pri: t.pri, status: 'prog', steps: t.steps.map(function (s) { return { g: s[0], t: s[1], h: s[2], v: s[3], st: '', at: '', n: '' }; }), log: [], parts: [], photos: [], time: [], prof: active || '' }); }

  /* ---------- 6) hook into the screens that were already here ---------- */
  var oldDetail = window.renderDetail;
  window.renderDetail = function () {
    oldDetail(); var o = find(openId), st = $('dSteps'); if (!o || !st || o.status === 'done') return;
    var begun = o.steps.some(function (s) { return s.st; });
    st.closest('.card').insertAdjacentHTML('beforebegin', '<button class="btn good block" id="dGuide" style="font-size:1.2rem;padding:18px;margin-bottom:10px">▶ ' + (begun ? 'Keep going, step by step' : 'Guide me step by step') + '</button>');
    $('dGuide').onclick = function () { start(o); };
  };
  var oldHow = window.renderHow;
  window.renderHow = function () { oldHow(); $('hList').querySelectorAll('[data-start]').forEach(function (b) { var n = document.createElement('button'); n.className = 'btn ghost sm'; n.style.marginLeft = '8px'; n.textContent = '👀 Practice it'; n.onclick = function () { demo(b.dataset.start); }; b.after(n); }); };
  $('hSearch').oninput = window.renderHow;

  /* "What's wrong?" box at the top of Orders */
  $('v-orders').insertAdjacentHTML('afterbegin', '<div class="card fixbox"><label for="fxQ">What’s wrong?</label><div class="inrow"><input id="fxQ" placeholder="Say it or type it: sink stopper, no heat, blinds" autocomplete="off"><button class="mic" data-mic="fxQ" aria-label="Talk">🎤</button></div><div id="fxR"></div></div>');
  bindMics($('v-orders'));
  if (SR) { var mic = $('v-orders').querySelector('[data-mic="fxQ"]'), run = mic.onclick; mic.onclick = function () { $('fxQ').value = ''; run.call(mic); var n = 0, iv = setInterval(function () { if ($('fxQ').value || ++n > 40) { clearInterval(iv); results(); } }, 400); }; }
  function results() {
    var q = $('fxQ').value.trim(), L = search(q);
    $('fxR').innerHTML = !q ? '' : L.map(function (r) { return r.f ? '<a class="opt2" href="../diagnostics/field/#go=' + r.f + '"><span>' + r.ic + '</span><span style="flex:1">' + esc(r.n) + '</span><span>›</span></a>' : '<button class="opt2" data-k="' + r.k + '"><span>' + r.ic + '</span><span style="flex:1">' + esc(r.n) + '</span><span>›</span></button>'; }).join('') + '<button class="opt2" data-k="other_custom"><span>🔧</span><span style="flex:1">' + (L.length ? 'None of these' : 'No match. Write it up') + '</span><span>›</span></button>';
    $('fxR').querySelectorAll('[data-k]').forEach(function (b) { b.onclick = function () { begin(b.dataset.k, q); }; });
  }
  $('fxQ').oninput = results;
  function begin(id, note) {
    var cust = prof() && prof().kind === 'customer';
    document.body.insertAdjacentHTML('beforeend', '<div class="sheet" id="bS"><div class="in"><h2>' + esc(TPL[id].n) + '</h2><label>' + (cust ? 'Service address' : 'Unit / location') + '</label><div class="inrow"><input id="bU" autocomplete="off"><button class="mic" data-mic="bU" aria-label="Talk">🎤</button></div><div class="meta" style="margin-top:6px">Kept private on this phone.</div><div style="display:flex;gap:8px;margin-top:14px"><button class="btn good" id="bG" style="flex:2;font-size:1.15rem">Start ›</button><button class="btn ghost" id="bN" style="flex:1">Cancel</button></div></div></div>');
    bindMics($('bS')); $('bN').onclick = function () { $('bS').remove(); };
    $('bG').onclick = function () { var P = prof(), o = makeOrder({ tpl: id, unit: $('bU').value.trim(), note: note, pri: (P && P.pri) || '', due: P && P.dueToday ? today() : '' }); $('bS').remove(); $('fxQ').value = ''; results(); openOrder(o.id); start(o); };
  }

  /* words sent over from the Diagnostics home page (#say=...) */
  function fromHome() { var m = location.hash.match(/[#&]say=([^&]*)/); if (!m || !active) return; var t = ''; try { t = decodeURIComponent(m[1]); } catch (e) {} history.replaceState(null, '', location.pathname); show('orders'); $('fxQ').value = t; results(); }
  var oldSign = window.signIn; window.signIn = function (id) { oldSign(id); fromHome(); };
  window.addEventListener('hashchange', fromHome);
  if (cur === 'howto') window.renderHow(); fromHome();
})();
