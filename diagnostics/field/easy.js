/* Easy start for Field Diagnostics (added Dec 22, 2026). Adds a plain-words start and read-aloud. Nothing else is changed. */
(function () {
  var JB = document.getElementById('v-jb'); if (!JB) return;
  function go(v) { var b = document.querySelector('nav button[data-v="' + v + '"]'); if (b) { show(v, b); if (v === 'ac') acMode('q'); if (v === 'rf') rfMode('q'); } }
  document.head.insertAdjacentHTML('beforeend', '<style>.ez{border:1px solid var(--line);border-radius:12px;background:var(--panel2);padding:14px;margin:0 0 12px}.ez h3{margin:0 0 10px;font-size:20px}.ez .g{display:grid;grid-template-columns:1fr 1fr;gap:8px}.ez button,.ez a{display:block;text-align:left;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:10px;padding:14px 12px;font-size:17px;font-weight:600;line-height:1.2;font-family:inherit;text-decoration:none;cursor:pointer}#ezR{position:fixed;right:12px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:40;border:0;border-radius:999px;background:var(--wire);color:#171B20;font-size:17px;font-weight:700;font-family:inherit;padding:14px 18px;box-shadow:0 3px 10px #0008}</style>');
  JB.insertAdjacentHTML('afterbegin', '<div class="ez"><h3>What’s going on?</h3><div class="g"><button data-g="fn">🔥 No heat</button><button data-g="ac">❄️ AC not cooling</button><button data-g="rf">🧊 Cooler or freezer warm</button><button data-g="ts">⚡ Thermostat or wiring</button><a href="../../maintenance/#say=" style="grid-column:1/-1">🚰 Sink, door, outlet, blinds or anything else</a></div></div>');
  JB.querySelectorAll('.ez [data-g]').forEach(function (b) { b.onclick = function () { go(b.dataset.g); }; });
  var ez = JB.querySelector('.ez'); window.addEventListener('load', function () { JB.insertBefore(ez, JB.firstChild); });
  function hash() { var m = location.hash.match(/#go=(ac|fn|rf|ts)\b/); if (m) { history.replaceState(null, '', location.pathname); go(m[1]); } }
  window.addEventListener('hashchange', hash); hash();

  /* read the part of the screen the tech is on: the current furnace step or the latest diagnosis */
  if (!(window.speechSynthesis && window.SpeechSynthesisUtterance)) return;
  var btn = document.createElement('button'); btn.id = 'ezR'; btn.type = 'button'; btn.textContent = '🔊 Read to me'; document.body.appendChild(btn);
  function vis(el) { return el && el.offsetParent !== null && el.innerText.trim(); }
  function text() {
    var v = document.querySelector('.view.on'), out = []; if (!v) return '';
    var bw = v.querySelector('#blw .bw'); if (vis(bw)) { var c = bw.cloneNode(true); c.querySelectorAll('.msg,label,.bn').forEach(function (e) { e.remove(); }); return Array.prototype.map.call(c.children, function (e) { return e.textContent; }).join('. ').replace(/[^\x20-\x7E°–—’Ω½¼]/g, '').slice(0, 1800); }
    ['#fdiag', '#fdone', '#rf-faults', '#ch-faults', '#faults'].forEach(function (q) { var e = v.querySelector(q); if (vis(e)) out.push(e.innerText); });
    if (!out.length) { var s = v.querySelector('.step.active'); if (vis(s)) out.push(s.innerText.replace('Yes — next', '').replace('No — stops here', '') + '. Tap yes, or no.'); }
    if (!out.length) v.querySelectorAll('.ck').forEach(function (e) { if (vis(e) && !e.querySelector('input').checked) out.push(e.innerText); });
    if (!out.length) v.querySelectorAll('.hintbox,.ez h3,.ez button,h2.sec').forEach(function (e) { if (vis(e)) out.push(e.innerText); });
    return out.join('. ').replace(/[^\x20-\x7E°–—’Ω½¼\n]/g, '').replace(/\s*\n+\s*/g, '. ').slice(0, 1800);
  }
  btn.onclick = function () { if (speechSynthesis.speaking) { speechSynthesis.cancel(); btn.textContent = '🔊 Read to me'; return; } var u = new SpeechSynthesisUtterance(text()); u.lang = 'en-US'; u.rate = .95; u.onend = u.onerror = function () { btn.textContent = '🔊 Read to me'; }; speechSynthesis.speak(u); btn.textContent = '⏹ Stop reading'; };
  window.addEventListener('pagehide', function () { speechSynthesis.cancel(); });
})();
