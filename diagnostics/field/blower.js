/* Blower swap and test path for the Furnace tab (added Dec 23, 2026).
   For when the furnace is apart: a blower or motor is being swapped, or a used one is going in.
   One step at a time, branches on the meter readings, keeps its place on the phone. The 8-step sequence is not changed. */
(function () {
  var V = document.getElementById('v-fn'); if (!V || typeof window.startFn !== 'function') return;
  var KEY = 'mfd_blower_v1', MAXAGE = 12 * 3600 * 1000, S = null;
  function blank() { return { on: false, at: Date.now(), path: ['off'], a: {}, f: {} }; }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function psc() { return S.a.type === 'cap'; }
  var LIVE = 'LIVE POWER. Keep hands, sleeves and tools clear of the wheel. Touch only with meter leads.';

  var PIC = '<div class="bn"><svg viewBox="0 0 320 178" role="img" aria-label="Bracket behind the slotted plate on the left and right. Screw 1 goes through the top slot. The big hole, 2, sits above the plate." style="width:100%;background:var(--panel);border-radius:10px;margin:0 0 12px"><rect x="14" y="10" width="292" height="26" fill="#9FB0B8"/><text x="160" y="28" text-anchor="middle" font-size="13" fill="#10222a">Shelf</text><text x="160" y="110" text-anchor="middle" font-size="14" fill="#fff">Blower</text><rect x="51" y="34" width="48" height="84" rx="4" fill="#F2A541"/><rect x="44" y="66" width="64" height="86" rx="6" fill="#D5DEE2"/><rect x="51" y="74" width="22" height="13" rx="6" fill="#10222a"/><rect x="51" y="130" width="22" height="13" rx="6" fill="#10222a"/><circle cx="62" cy="80" r="10" fill="#0E8F55" stroke="#fff" stroke-width="2"/><text x="62" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">1</text><circle cx="75" cy="54" r="10" fill="#10222a" stroke="#fff" stroke-width="2"/><text x="75" y="59" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">2</text><text x="75" y="170" text-anchor="middle" font-size="14" font-weight="700" fill="#F2A541">Left</text><rect x="221" y="34" width="48" height="84" rx="4" fill="#F2A541"/><rect x="212" y="66" width="64" height="86" rx="6" fill="#D5DEE2"/><rect x="247" y="74" width="22" height="13" rx="6" fill="#10222a"/><rect x="247" y="130" width="22" height="13" rx="6" fill="#10222a"/><circle cx="258" cy="80" r="10" fill="#0E8F55" stroke="#fff" stroke-width="2"/><text x="258" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">1</text><circle cx="245" cy="54" r="10" fill="#10222a" stroke="#fff" stroke-width="2"/><text x="245" y="59" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">2</text><text x="245" y="170" text-anchor="middle" font-size="14" font-weight="700" fill="#F2A541">Right</text></svg>Slotted-plate style. Orange is the bracket, behind the plate. Yours may look different.</div>';

  /* each step: t title, w words, live warning, o options [label, next, style, saved answer], n note fields */
  var Q = {
    off: { t: 'Turn the power off', w: 'Furnace switch off and breaker off. Check with your meter that it is dead. If you smell gas, stop, leave, and call the gas company from outside.', o: function () { return [['Power is off', fcat ? 'src' : 'cat', 'y', 'Off, checked']]; } },
    cat: { t: 'What pipe goes out the top?', w: 'This picks the furnace type for your log.', o: [['White plastic pipe', 'src', '', '90'], ['Metal pipe with a small fan motor', 'src', '', '80'], ['Metal hood, pilot light', 'src', '', '70']] },
    src: { t: 'Where did this blower come from?', w: 'If a control board or transformer is already attached, it probably came out of another furnace.', o: [['New in the box', 'label', '', 'New in box'], ['Out of another furnace', 'label', '', 'Used, from another furnace'], ['Not sure', 'label', '', 'Not sure']] },
    label: { t: 'Take the photos', w: 'Motor label, furnace label, and all the wiring before you move a wire. Type the numbers if you can read them.', n: [['ms', 'Motor serial or date code'], ['fs', 'Furnace serial']], o: [['Photos taken', 'wheel', 'y', 'Taken']] },
    wheel: { t: 'Spin the wheel by hand', w: 'Power still off. Does it turn freely, with no rubbing or grinding?', o: [['Spins free', 'plugs', 'y', 'Spins free'], ['Rubs or grinds', 'rub', 'x', 'Rubs or grinds']] },
    rub: { t: 'Fix the rub first', w: 'Look for a bent housing. Center the wheel on the shaft. Tighten the set screw on the flat of the shaft. Check the motor mount. If the shaft itself grinds, the bearings are bad and that motor should not go in.', o: [['Fixed, it spins free', 'plugs', 'y', 'Rub fixed'], ['Still rubs or grinds', 'r_mech', 'x', 'Still rubs']] },
    plugs: { t: 'Look at the plugs and wires', w: 'Look for a pushed-back pin, a burned spot or a cut wire.', o: [['All good', 'type', 'y', 'Good'], ['Found damage', 'r_harn', 'x', 'Damaged']] },
    type: { t: 'Which kind of motor?', w: 'Look at the board and the motor.', o: [['Board says 24V MTR TAPS, no capacitor', 'board', '', 'tap'], ['Motor has a capacitor', 'board', '', 'cap'], ['Something else, or not sure', 'board', '', 'other']] },
    board: { t: 'One board, mounted', w: 'Pick one board to use and take the other one out. Screw the board to its bracket. Never turn the power on with a board lying loose on metal. Match every wire to the diagram on the furnace door.', o: [['One board, mounted and wired', 'inst', 'y', 'One board, mounted']] },
    inst: { t: 'Put the blower in', w: 'Power still off. Slide it in, put the screws in, connect the ground wire, and clear out your tools.', o: [['Blower is in', 'brk', 'y', 'Installed']] },
    brk: { t: 'Lock the blower in', pic: 1, w: 'Power still off. Push the blower all the way back until it stops. If yours has a hanging plate with two slots, slide the bracket behind it, big hole up, worn marks facing you. Screw 1 goes through the top slot into the worn small hole. Screw 2 goes through the big hole, if there is a screw hole behind it. Do both sides. Start every screw by hand, then tighten. Pull on the blower. It should not slide or rattle.', o: [['Both sides are tight', 'tidy', 'y', 'Tight on both sides'], ['Bracket or screw won’t fit, or is missing', 'brkx', 'x', 'Problem']] },
    brkx: { t: 'Match it to a good one', w: 'Look at the blower that came out, or at the same furnace in another unit, and copy how the bracket sits. Take a photo of it. The side with screw-head marks faces you. If a tab is a little bent, straighten it once with pliers. If it is cracked or the holes are stripped, replace it. Don’t drill new holes in the shelf, and don’t use longer screws. They can hit wiring or the heat exchanger.', o: [['Fixed, both sides are tight', 'tidy', 'y', 'Bracket fixed'], ['I need parts', 'r_parts', 'x', 'Parts needed']] },
    tidy: { t: 'Tie the wires back', w: 'Keep every wire away from the blower wheel and off sharp metal. Put the bundles back in their clips. Make sure no bare wire ends touch each other on the thermostat strip. Spin the wheel by hand one more time.', o: [['Wires are clear, wheel spins', 'fan', 'y', 'Clear of the wheel']] },
    fan: { t: 'Fan-only test', live: 1, w: 'Thermostat to Off, fan to On, so the burners do not light. Turn the power on with the door switch held in. Give it a full minute. Does the blower run?', o: [['It runs', 'heat', 'y', 'Runs'], ['It does not run', 'meter', 'x', 'Does not run']] },
    meter: { t: 'Do you have a meter?', w: 'Without readings you cannot tell a bad motor from a bad board.', o: [['Yes, I have a meter', function () { return S.a.type === 'other' ? 'r_other' : 'line'; }, 'y', 'Yes'], ['No meter', 'r_nomtr', 'x', 'No']] },
    line: { t: 'Check for 120 volts at the motor', live: 1, w: function () { return psc() ? 'Meter on AC volts. Speed wire to neutral, with the fan still calling. About 120?' : 'Meter on AC volts. The two power wires at the motor plug, with the fan still calling. About 120?'; }, n: [['v1', 'Volts you read']], o: [['Yes, about 120', function () { return psc() ? 'cap' : 'tap'; }, 'y', 'Yes'], ['No', 'feed', 'x', 'No']] },
    tap: { t: 'Check for 24 volts at the motor', live: 1, w: 'Meter on AC volts. Fan tap wire to common, at the motor plug. About 24?', n: [['v2', 'Volts you read']], o: [['Yes, about 24', 'r_motor', 'y', 'Yes'], ['No', 'btap', 'x', 'No']] },
    btap: { t: 'Same check, at the board', live: 1, w: 'On the board, FAN to COM on the motor tap block. About 24?', n: [['v3', 'Volts you read']], o: [['Yes, about 24', 'r_harn', 'y', 'Yes'], ['No', 'g', 'x', 'No']] },
    feed: { t: 'Is 120 reaching the board?', live: 1, w: 'Line in to neutral on the board. About 120?', n: [['v4', 'Volts you read']], o: [['Yes, about 120', function () { return psc() ? 'g' : 'bout'; }, 'y', 'Yes'], ['No', 'r_feed', 'x', 'No']] },
    bout: { t: 'Is 120 leaving the board?', live: 1, w: 'Blower terminal, often marked BL-1, to neutral. About 120?', n: [['v5', 'Volts you read']], o: [['Yes, about 120', 'r_harn', 'y', 'Yes'], ['No', 'g', 'x', 'No']] },
    g: { t: 'Is the fan call reaching the board?', live: 1, w: 'G to C where the thermostat wires land. About 24?', n: [['v6', 'Volts you read']], o: [['Yes, about 24', 'r_board', 'y', 'Yes'], ['No', 'r24', 'x', 'No']] },
    r24: { t: 'Does the board have 24 volts at all?', live: 1, w: 'R to C on the same strip. About 24?', n: [['v7', 'Volts you read']], o: [['Yes, about 24', 'r_stat', 'y', 'Yes'], ['No', 'r_xfmr', 'x', 'No']] },
    cap: { t: 'Test the capacitor', w: 'Power OFF first. Discharge the capacitor before you touch it. Take a wire off and read it on the capacitor setting. Is it within the range printed on its label?', n: [['uf', 'Microfarads you read']], o: [['In range', 'r_motor', 'y', 'In range'], ['Low, or bulged', 'r_cap', 'x', 'Bad'], ['Can’t test it', 'r_capx', '', 'Not tested']] },
    heat: { t: 'Now run a heat call', live: 1, w: 'Set the thermostat to Heat, fan on Auto, five degrees up. Burners should light, then the blower comes on by itself in about a minute. Watch a full cycle. Does it all work?', o: [['Full cycle works', 'r_good', 'y', 'Full cycle works'], ['It stops somewhere', 'r_seq', 'x', 'Stops']] }
  };
  /* results: h headline, d do next, m line for the text message */
  var R = {
    r_parts: { h: 'Don’t run it loose', d: 'Leave the power off. A blower that is not fastened can shift and hit the housing. Get the bracket or screws by the furnace model number, then come back to this step.', m: 'The blower is in, but I need a mounting bracket or screws to fasten it. I left the power off until it is secured.' },
    r_mech: { h: 'Don’t install this blower', d: 'The wheel or bearings are bad. Use a different blower.', m: 'The blower rubs or grinds by hand, so I did not install it. We need a different one.' },
    r_harn: { h: 'The problem is the wiring or a plug', d: 'Power off. Repair or replace the damaged wire or plug, reseat it, then test again. Don’t replace the motor for this.', m: 'I found a wiring or plug problem between the board and the motor. That needs to be fixed before the motor is replaced.' },
    r_motor: { h: 'The motor is bad', d: 'It is getting everything it needs and still won’t run. Power off. Replace the motor.', m: 'The motor has the power it needs and does not run. This motor is bad.' },
    r_cap: { h: 'Replace the capacitor first', d: 'Same microfarads and the same or higher volts. Then test again before you blame the motor.', m: 'The blower capacitor tested bad. I need a matching capacitor before we replace the motor.' },
    r_capx: { h: 'Try a new matching capacitor first', d: 'The motor has power. The capacitor or the motor is bad, and the capacitor is the cheaper part. Then test again.', m: 'The motor has power but does not run. I need to test or replace the capacitor to know if it is the motor.' },
    r_board: { h: 'The board is the problem', d: 'The fan call gets there and the board does not send power out. Power off. Reseat the plugs, test once more, then replace the board. A new motor will not fix this.', m: 'The fan call reaches the control board, but the board is not sending power to the motor. The board needs to be replaced, not the motor.' },
    r_feed: { h: 'Power isn’t reaching the board', d: 'Check the breaker, the furnace switch, the door switch and the wire connections, in that order.', m: 'There is no 120 volts at the furnace board. I am checking the breaker, switch and door switch before any parts.' },
    r_stat: { h: 'The fan call isn’t getting through', d: 'Check that the fan is set to On. Then check the G wire at both ends.', m: 'The board has 24 volts, but the thermostat fan call is not reaching it. It is the thermostat or its wire, not the motor.' },
    r_xfmr: { h: 'No 24 volts', d: 'Check the small fuse on the board first. If it is good, check the transformer: 120 in and 24 out. If the fuse blows again, find the short.', m: 'The furnace has no 24-volt power. I am checking the board fuse and transformer before the motor.' },
    r_nomtr: { h: 'Stop here until you have a meter', d: 'Turn the power off. Guessing is how good motors get replaced.', m: 'The blower is in and does not run. I need a meter to tell if it is the motor or the board, so please hold off on ordering parts.' },
    r_other: { h: 'Look up this motor’s own test', d: 'Turn the power off. Some motors use a plug that these checks don’t fit, and testing it wrong can damage it. Use the diagram on the door and the motor’s model number.', m: 'The blower is in and does not run. I am looking up the test for this motor type before we order parts.' },
    r_good: { h: 'It works', d: 'Turn it off, put the doors back on tight, and run it once more. Write down the blower amps and the air temperatures below.', m: 'The blower is in, and the furnace ran a full heat cycle.' },
    r_seq: { h: 'The blower is good. Find where heat stops', d: 'Use the 8-step heat check. It will show the step that fails.', m: 'The blower runs. The furnace is stopping somewhere in the heat cycle, and I am tracing it now.' }
  };
  var NAMES = { brk: 'Fastened', brkx: 'Bracket', tidy: 'Wires', src: 'Blower', ms: 'Motor serial', fs: 'Furnace serial', wheel: 'Wheel', rub: 'Rub', plugs: 'Plugs', fan: 'Fan-only test', line: '120V at motor', tap: '24V at motor', btap: '24V tap at board', feed: '120V into board', bout: '120V out of board', g: 'G to C', r24: 'R to C', cap: 'Capacitor', heat: 'Heat cycle' };
  var READ = { line: 'v1', tap: 'v2', btap: 'v3', feed: 'v4', bout: 'v5', g: 'v6', r24: 'v7', cap: 'uf' };

  document.head.insertAdjacentHTML('beforeend', '<style>#blw{margin:0 0 12px}#blwGo{display:block;width:100%;text-align:left;border:2px solid var(--wire);background:var(--panel2);color:var(--ink);border-radius:12px;padding:16px;font-weight:700;font-size:19px;line-height:1.25;font-family:inherit;cursor:pointer}#blwGo small{display:block;font-weight:500;font-size:15px;opacity:.85;margin-top:4px}#v-fn.bw-on>*:not(#blw){display:none!important}.bw{border:2px solid var(--wire);border-radius:14px;background:var(--panel2);padding:18px 16px}.bw h3{margin:4px 0 10px;font-size:25px;line-height:1.15}.bw p{font-size:18px;line-height:1.45;margin:0 0 14px}.bw .bn{font-size:15px;opacity:.8}.bw .lv{background:#7A1F14;color:#fff;border-radius:10px;padding:12px;font-weight:700;font-size:17px;line-height:1.35;margin:0 0 12px}.bw button{display:block;width:100%;min-height:58px;margin:0 0 10px;border:1px solid var(--line);border-radius:12px;background:var(--panel);color:var(--ink);font-weight:700;font-size:18px;line-height:1.2;font-family:inherit;padding:12px;cursor:pointer}.bw button.y{background:#4FC28B;color:#0d1a14;border:0}.bw button.x{background:#E8604F;color:#1c0906;border:0}.bw label{display:block;font-size:15px;margin:0 0 12px}.bw input{display:block;width:100%;box-sizing:border-box;margin-top:4px;font-size:18px;padding:12px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink)}.bw .msg{white-space:pre-wrap;background:var(--panel);border-radius:10px;padding:12px;font-size:16px;line-height:1.45;margin:0 0 12px}.bwx{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:10px 0 80px}.bwx button{border:1px solid var(--line);background:none;color:var(--ink);border-radius:10px;padding:14px 6px;font-weight:600;font-size:15px;font-family:inherit;cursor:pointer}</style>');
  V.insertAdjacentHTML('afterbegin', '<div id="blw"></div>');
  var B = document.getElementById('blw');

  function save() { try { S.at = Date.now(); localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function load() { try { var s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && s.path && s.path.length && Date.now() - s.at < MAXAGE && s.path.every(function (k) { return Q[k] || R[k]; })) return s; } catch (e) {} return blank(); }
  function cur() { return S.path[S.path.length - 1]; }
  function val(x) { return typeof x === 'function' ? x() : x; }
  function readings() {
    var out = []; S.path.forEach(function (k) {
      if (!S.a[k]) return; if (k === 'label') { ['ms', 'fs'].forEach(function (i) { if (S.f[i]) out.push(NAMES[i] + ': ' + S.f[i]); }); return; }
      if (NAMES[k]) out.push(NAMES[k] + ': ' + S.a[k] + (READ[k] && S.f[READ[k]] ? ' (' + S.f[READ[k]] + (k === 'cap' ? ' uF' : ' V') + ')' : ''));
    }); if (S.f.fixed) out.push('Fixed along the way: ' + S.f.fixed); return out;
  }
  function message() { return 'Unit ___: ' + R[cur()].m + '\n\nWhat I checked:\n' + readings().map(function (x) { return '- ' + x; }).join('\n'); }
  function draw(scroll) {
    if (!S.on) {
      V.classList.remove('bw-on');
      B.innerHTML = '<button type="button" id="blwGo">🌀 ' + (S.path.length > 1 ? 'Go back to my blower swap' : 'Blower swap or blower won’t run') + '<small>Use this when the furnace is apart or a motor is going in.</small></button>';
      document.getElementById('blwGo').onclick = function () { S.on = true; save(); draw(1); }; return;
    }
    V.classList.add('bw-on'); var k = cur(), q = Q[k], h;
    if (q) {
      h = '<div class="bw"><div class="bn">Blower swap · step ' + S.path.length + '</div><h3>' + q.t + '</h3>' + (q.pic ? PIC : '') + (q.live ? '<div class="lv">⚠️ ' + LIVE + '</div>' : '') + '<p>' + val(q.w) + '</p>' +
        (q.n || []).map(function (n) { return '<label>' + n[1] + ' (optional)<input data-n="' + n[0] + '" value="' + esc(S.f[n[0]]) + '" autocomplete="off"' + (/^(v|uf)/.test(n[0]) ? ' inputmode="decimal"' : '') + '></label>'; }).join('') +
        val(q.o).map(function (o, i) { return '<button type="button" class="' + (o[2] || '') + '" data-o="' + i + '">' + o[0] + '</button>'; }).join('') + '</div>';
    } else {
      h = '<div class="bw"><div class="bn">What you found</div><h3>' + R[k].h + '</h3><p>' + R[k].d + '</p>' +
        (k === 'r_seq' ? '<button type="button" class="y" data-r="seq">Open the 8-step heat check</button>' : '') +
        (k !== 'r_good' && k !== 'r_seq' && k !== 'r_mech' && k !== 'r_parts' ? '<button type="button" data-r="again">Fixed it. Test the blower again</button>' : '') +
        '<button type="button" class="' + (k === 'r_seq' ? '' : 'y') + '" data-r="log">Put this in my repair notes</button><div class="bn">Message you can send:</div><div class="msg">' + esc(message()) + '</div><button type="button" data-r="send">Copy or share the message</button></div>';
    }
    B.innerHTML = h + '<div class="bwx"><button type="button" data-r="back">← Back</button><button type="button" data-r="new">Start over</button><button type="button" data-r="close">Close</button></div>';
    if (scroll) B.scrollIntoView({ block: 'start' });
  }
  B.addEventListener('input', function (e) { var n = e.target.dataset.n; if (n) { S.f[n] = e.target.value.trim(); save(); } });
  B.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var k = cur();
    if (b.dataset.o != null) { var o = val(Q[k].o)[+b.dataset.o]; S.a[k] = o[3]; if (k === 'cat') window.startFn(o[3]), markCat(o[3]); S.path.push(val(o[1])); save(); draw(1); return; }
    var r = b.dataset.r; if (!r) return;
    if (r === 'back') { if (S.path.length > 1) { S.path.pop(); delete S.a[cur()]; } else S.on = false; }
    else if (r === 'close') S.on = false;
    else if (r === 'new') { if (S.path.length > 1 && !confirm('Start the blower swap over? Your answers here will be cleared.')) return; S = blank(); S.on = true; }
    else if (r === 'again') { /* keep what was fixed, clear the old meter answers, go back to the test (or on with the install) */
      S.f.fixed = (S.f.fixed ? S.f.fixed + ', ' : '') + R[k].h; var at = S.path.indexOf('fan');
      if (at < 0) { S.a.plugs = 'Repaired'; S.path[S.path.length - 1] = 'type'; }
      else { S.path.slice(at).forEach(function (p) { delete S.a[p]; if (READ[p]) delete S.f[READ[p]]; }); S.path = S.path.slice(0, at + 1); }
    }
    else if (r === 'seq') { S.on = false; save(); draw(); window.startFn(fcat || '90'); markCat(fcat); document.getElementById('seq').scrollIntoView({ block: 'start' }); return; }
    else if (r === 'send') { send(message(), b); return; }
    else if (r === 'log') { log(); return; }
    save(); draw(1);
  });
  function markCat(c) { document.querySelectorAll('.cat').forEach(function (x) { x.classList.toggle('on', x.dataset.c === c); }); }
  function send(t, b) {
    function copied() { b.textContent = 'Copied. Paste it in your text.'; }
    function copy() { if (navigator.clipboard) navigator.clipboard.writeText(t).then(copied, function () { b.textContent = 'Hold the message above to copy it'; }); else b.textContent = 'Hold the message above to copy it'; }
    if (navigator.share) navigator.share({ text: t }).catch(function (e) { if (e && e.name !== 'AbortError') copy(); }); else copy();
  }
  function log() {
    var fd = document.getElementById('fdiag'), k = cur();
    if (!fcat) { var c = S.a.cat || '90'; window.startFn(c); markCat(c); }
    else if (fd.style.display === 'block' && confirm('An earlier furnace checklist is still on this screen. OK clears it so it is not saved with this job. Cancel keeps it.')) { window.startFn(fcat); fd.innerHTML = ''; }
    LAST.fn = 'Blower swap: ' + R[k].h;
    var n = document.getElementById('fn-notes'), add = 'Blower swap: ' + R[k].h + '. ' + readings().join('; ') + '.';
    if (n.value.indexOf(add) < 0) n.value = (n.value.trim() ? n.value.trim() + '\n' : '') + add;
    n.dispatchEvent(new Event('input', { bubbles: true }));
    S.on = false; save(); draw();
    var p = document.getElementById('fn-save'); p.style.display = 'block'; document.getElementById('freset').style.display = 'block'; p.scrollIntoView({ block: 'start' });
  }
  function open() { var b = document.querySelector('nav button[data-v="fn"]'); if (b) show('fn', b); S.on = true; save(); draw(1); }
  window.openBlower = open;
  var g = document.querySelector('.ez .g'); if (g) { var h = document.createElement('button'); h.type = 'button'; h.style.gridColumn = '1/-1'; h.textContent = '🌀 Blower swap or blower won’t run'; h.onclick = open; g.insertBefore(h, g.firstChild); }
  S = load(); draw();
  function hash() { if (/#go=blower\b/.test(location.hash)) { history.replaceState(null, '', location.pathname); open(); } }
  window.addEventListener('hashchange', hash); hash();
})();
