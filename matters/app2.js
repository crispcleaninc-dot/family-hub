/* MatterMind 2.0 — sign-in, offline, Today, Steps and alerts.
 * Loaded after the original screens, which are kept as they were. No personal data lives in this public file. */
(function () {
'use strict';
var KEEP = 'mm.device', LOCK_MS = 20 * 60000, key = null, token = null, today = null, view = 'today', offline = false, hiddenAt = 0, waitingHash = '', gateUp = false;
var QUEUE_OK = { setTaskStatus: 1, snoozeTask: 1, addMatterNote: 1, saveTask: 1, setFollowUp: 1, dismissAlert: 1, saveMindClear: 1 };
var READS = { getBootstrap: 1, getMatterBundle: 1, getToday: 1, getMindClear: 1, getNotifyPrefs: 1 };
function $(id) { return document.getElementById(id); }
function saved() { try { return JSON.parse(localStorage.getItem(KEEP) || 'null'); } catch (e) { return null; } }

/* ---------- device storage (encrypted with the PIN) ---------- */
function db() { return new Promise(function (ok, no) { var r = indexedDB.open('mattermind', 1); r.onupgradeneeded = function () { r.result.createObjectStore('kv'); }; r.onsuccess = function () { ok(r.result); }; r.onerror = function () { no(r.error); }; }); }
function raw(mode, fn) { return db().then(function (d) { return new Promise(function (ok, no) { var t = d.transaction('kv', mode), q = fn(t.objectStore('kv')); t.oncomplete = function () { d.close(); ok(q && q.result); }; t.onerror = t.onabort = function () { d.close(); no(t.error); }; }); }); }
function rawGet(k) { return raw('readonly', function (s) { return s.get(k); }); }
function rawSet(k, v) { return raw('readwrite', function (s) { return s.put(v, k); }); }
function b64(u) { var s = ''; new Uint8Array(u).forEach(function (c) { s += String.fromCharCode(c); }); return btoa(s); }
function un64(s) { return Uint8Array.from(atob(s), function (c) { return c.charCodeAt(0); }); }
function derive(pin, salt) {
  return crypto.subtle.importKey('raw', new TextEncoder().encode(pin), 'PBKDF2', false, ['deriveKey']).then(function (k) {
    return crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: salt, iterations: 310000 }, k, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
  });
}
function seal(k, obj) { var iv = crypto.getRandomValues(new Uint8Array(12)); return crypto.subtle.encrypt({ name: 'AES-GCM', iv: iv }, k, new TextEncoder().encode(JSON.stringify(obj))).then(function (c) { return { iv: b64(iv), c: b64(c) }; }); }
function unseal(k, o) { return crypto.subtle.decrypt({ name: 'AES-GCM', iv: un64(o.iv) }, k, un64(o.c)).then(function (b) { return JSON.parse(new TextDecoder().decode(b)); }); }
function cacheGet(n) { return key ? rawGet('c:' + n).then(function (o) { return o ? unseal(key, o) : null; }).catch(function () { return null; }) : Promise.resolve(null); }
function cacheSet(n, v) { return key ? seal(key, v).then(function (o) { return rawSet('c:' + n, o); }).catch(function () {}) : Promise.resolve(); }
function wipe() { localStorage.removeItem(KEEP); key = token = null; return raw('readwrite', function (s) { return s.clear(); }).catch(function () {}); }

/* ---------- talking to the server ---------- */
function post(q, ms) {
  var c = new AbortController(), t = setTimeout(function () { c.abort(); }, ms || 60000);
  return fetch(window.MM_RELAY, { method: 'POST', body: JSON.stringify(q), signal: c.signal, credentials: 'omit' })
    .then(function (r) { if (!r.ok) throw new Error('net'); return r.json(); })
    .catch(function () { var e = new Error("Can't reach MatterMind right now."); e.net = true; throw e; })
    .finally(function () { clearTimeout(t); })
    .then(function (j) { if (j.ok) return j; var e = new Error(j.error || 'Something went wrong.'); e.signin = j.signin; throw e; });
}
function call(fn, args) { return post({ a: 'call', t: token, fn: fn, args: args || [] }, 330000).then(function (j) { setOffline(false); return j.r; }); }
function cname(fn, args) { return fn + (args && args.length ? ':' + args[0] : ''); }
function setOffline(v) { if (offline !== v) { offline = v; if (view === 'today' && today && !state.matterId) drawToday(); if (!v) flush(); } }

/* Same name and shape as the original helper, so every existing screen keeps working. */
window.server = function (fn, args, cb) {
  args = args || [];
  var isRead = READS[fn];
  (qLen() && !isRead ? flush() : Promise.resolve()).then(function () { return call(fn, args); }).then(function (r) {
    if (isRead) cacheSet(cname(fn, args), r);
    if (cb) cb(r);
  }).catch(function (e) {
    if (e.signin) { setLoading(false); return wipe().then(function () { gate('email', 'Please sign in again.'); }); }
    if (e.net) {
      setOffline(true);
      if (isRead) return cacheGet(cname(fn, args)).then(function (r) {
        setLoading(false);
        if (r !== null && cb) cb(r); else toast("You're offline and this hasn't been saved on this device yet.", true);
      });
      if (QUEUE_OK[fn]) return enqueue(fn, args).then(function (r) { if (cb) cb(r); toast('Saved on this device. It will sync when you are back online.', false, true); }).catch(function (x) { setLoading(false); toast(x.message, true); });
      setLoading(false); return toast('This needs the internet. Try again when you are back online.', true);
    }
    setLoading(false); toast(e.message || String(e), true);
  });
};
function q() { return cacheGet('queue').then(function (x) { return x || []; }); }
function qLen() { return Number(localStorage.getItem('mm.q') || 0); }
function putQ(l) { localStorage.setItem('mm.q', String(l.length)); return cacheSet('queue', l); }
function enqueue(fn, args) {
  if (fn === 'saveTask' && !args[0].id && !args[0].key) args[0].key = 'app-' + crypto.randomUUID();
  if (/^TMP/.test(String(args[0] && args[0].id || args[0]))) return Promise.reject(Object.assign(new Error('Reconnect first, then change this new step.'), {}));
  return q().then(function (l) { if (fn === 'saveMindClear') l = l.filter(function (x) { return x.fn !== fn; }); l.push({ fn: fn, args: args }); return putQ(l); }).then(function () { return local(fn, args); });
}
/* Show the change right away on the saved copy */
function local(fn, a) {
  var b = state.bundle, t;
  function inToday(id, f) { if (today) { today.steps = today.steps.filter(function (s) { return s.id !== id || f(s); }); cacheSet('getToday', today); } }
  if (fn === 'setTaskStatus') { t = b && b.tasks.find(function (x) { return x.id === a[0]; }); if (t) t.status = a[1]; inToday(a[0], function () { return a[1] !== 'Completed'; }); }
  if (fn === 'snoozeTask') { t = b && b.tasks.find(function (x) { return x.id === a[0]; }); [t].concat(today ? today.steps.filter(function (s) { return s.id === a[0]; }) : []).forEach(function (s) { if (s) { s.snoozeUntil = a[1]; if (s.dueKind !== 'Deadline' && s.dueDate < a[1]) s.dueDate = a[1]; } }); if (today) cacheSet('getToday', today); }
  if (fn === 'saveTask' && b) { t = b.tasks.find(function (x) { return x.id === a[0].id; }); if (t) Object.assign(t, a[0]); else b.tasks.push(Object.assign({ createdAt: '' }, a[0], { id: 'TMP-' + a[0].key })); }
  if (fn === 'addMatterNote' && b) b.timeline.unshift({ id: 'TMP', date: iso(0), type: 'Update', title: a[1], details: '' });
  if (b) cacheSet('getMatterBundle:' + b.matter.id, b);
  return { ok: true };
}
var flushing = null;
function flush() {
  if (flushing || !token || !qLen()) return flushing || Promise.resolve();
  flushing = q().then(function step(l) {
    if (!l.length) { toast('Everything is synced.', false, true); return loadToday(); }
    return call(l[0].fn, l[0].args).catch(function (e) { if (e.net || e.signin) throw e; toast('One change could not be saved: ' + e.message, true); })
      .then(function () { l.shift(); return putQ(l); }).then(function () { return step(l); });
  }).catch(function () {}).finally(function () { flushing = null; });
  return flushing;
}

/* ---------- sign-in and PIN ---------- */
function gate(step, msg) {
  gateUp = true;
  var g = $('gate'); if (!g) { g = document.createElement('div'); g.id = 'gate'; g.className = 'gate'; document.body.appendChild(g); }
  var H = {
    email: '<h1>MatterMind</h1><p>Your personal matters, steps and deadlines. This app is private, so we\'ll email you a code to make sure it\'s you.</p><div class="err" role="alert"></div><button id="gGo">Email me a code</button><button class="q" id="gAlt">I already have a code</button>',
    code: '<h1>Enter your code</h1><p id="gMsg">Check your email for a 6-digit code. It lasts 10 minutes.</p><input id="gIn" inputmode="numeric" autocomplete="one-time-code" maxlength="6" aria-label="6-digit code"><div class="err" role="alert"></div><button id="gGo">Continue</button><button class="q" id="gAlt">Send a new code</button>',
    make: '<h1>Choose a PIN</h1><p>You\'ll use this PIN to open MatterMind on this device. Use 4 to 8 numbers.</p><input id="gIn" type="password" inputmode="numeric" autocomplete="new-password" maxlength="8" aria-label="New PIN"><input id="gIn2" type="password" inputmode="numeric" autocomplete="new-password" maxlength="8" aria-label="Type the PIN again" placeholder="Again"><div class="err" role="alert"></div><button id="gGo">Save PIN</button>',
    pin: '<h1>Welcome back</h1><p>Enter your PIN.</p><input id="gIn" type="password" inputmode="numeric" autocomplete="current-password" maxlength="8" aria-label="PIN"><div class="err" role="alert"></div><button id="gGo">Open</button><button class="q" id="gAlt">Forgot PIN</button>'
  };
  g.innerHTML = '<div class="box">' + H[step] + '</div>';
  var err = g.querySelector('.err'), go = $('gGo'), alt = $('gAlt'), inp = $('gIn');
  err.textContent = msg || '';
  function busy(v) { go.disabled = v; go.style.opacity = v ? .6 : 1; }
  function fail(e) { busy(false); err.textContent = e.message || String(e); if (inp) inp.select(); }
  function send() { busy(true); err.textContent = ''; post({ a: 'code' }).then(function (r) { gate('code'); $('gMsg').textContent = 'We sent a 6-digit code to ' + r.to + '. It lasts 10 minutes.'; }).catch(fail); }
  if (inp) { setTimeout(function () { inp.focus(); }, 50); g.querySelectorAll('input').forEach(function (i) { i.onkeydown = function (e) { if (e.key === 'Enter') go.click(); }; }); }
  if (step === 'email') { go.onclick = send; alt.onclick = function () { gate('code'); }; }
  if (step === 'code') {
    alt.onclick = send;
    go.onclick = function () { busy(true); post({ a: 'verify', code: inp.value, label: deviceName() }).then(function (r) { gate.fresh = r; gate('make'); }).catch(fail); };
  }
  if (step === 'make') go.onclick = function () {
    var p = inp.value; if (!/^\d{4,8}$/.test(p)) return fail(new Error('Use 4 to 8 numbers.')); if (p !== $('gIn2').value) return fail(new Error("Those PINs don't match."));
    busy(true); var salt = crypto.getRandomValues(new Uint8Array(16)), f = gate.fresh;
    raw('readwrite', function (s) { return s.clear(); }).catch(function () {}).then(function () { return derive(p, salt); }).then(function (k) { key = k; token = f.token; return seal(k, { t: f.token }); }).then(function (o) {
      localStorage.setItem(KEEP, JSON.stringify({ salt: b64(salt), box: o, bad: 0 })); localStorage.setItem('mm.q', '0');
      return rawSet('push', { t: f.push, relay: window.MM_RELAY });
    }).then(open2).catch(fail);
  };
  if (step === 'pin') {
    alt.onclick = function () { if (confirm('Sign in again with an emailed code? Changes that have not synced from this device will be lost.')) wipe().then(function () { gate('email'); }); };
    go.onclick = function () {
      var s = saved(); busy(true);
      derive(inp.value, un64(s.salt)).then(function (k) { return unseal(k, s.box).then(function (o) { key = k; token = o.t; s.bad = 0; localStorage.setItem(KEEP, JSON.stringify(s)); open2(); }); })
        .catch(function () { s.bad = (s.bad || 0) + 1; localStorage.setItem(KEEP, JSON.stringify(s)); if (s.bad >= 8) return wipe().then(function () { gate('email', 'Too many wrong PINs. Sign in with a code.'); }); fail(new Error('That PIN is not right. ' + (8 - s.bad) + ' tries left.')); });
    };
  }
}
function deviceName() { var u = navigator.userAgent; return (/Android/.test(u) ? 'Android phone' : /iPhone|iPad/.test(u) ? 'iPhone or iPad' : /Windows/.test(u) ? 'Windows computer' : /Mac/.test(u) ? 'Mac' : 'Device'); }
function open2() { gateUp = false; var g = $('gate'); if (g) g.remove(); boot(); }
function lock() { key = token = null; state.bundle = null; state.matterId = null; $('content').innerHTML = ''; $('matterList').innerHTML = ''; closeModal(); gate('pin'); }
document.addEventListener('visibilitychange', function () {
  if (document.hidden) hiddenAt = Date.now();
  else if (key && hiddenAt && Date.now() - hiddenAt > LOCK_MS) lock();
  else if (key && hiddenAt && Date.now() - hiddenAt > 60000 && !$('modalWrap').classList.contains('show')) loadToday();
});
window.addEventListener('online', function () { if (token) flush(); });

/* ---------- start ---------- */
window.onload = null;
window.init = function () {
  setLoading(false); nav(); waitingHash = location.hash;
  if (!window.MM_RELAY) { $('content').textContent = 'MatterMind is not connected yet.'; return; }
  gate(saved() ? 'pin' : 'email');
};
function boot() {
  Promise.all([cacheGet('getBootstrap'), cacheGet('getToday')]).then(function (c) {
    if (c[0]) { state.boot = c[0]; renderSidebar(); refreshBadges(); }
    if (c[1]) { today = c[1]; }
    if (!goHash(waitingHash)) showDashboard();
    waitingHash = '';
    server('getBootstrap', [], function (d) { state.boot = d; renderSidebar(); refreshBadges(); if (view === 'today' && !state.matterId) drawToday(); });
    loadToday(); refreshPush();
    if (qLen()) flush();
  });
}
function loadToday() {
  if (!token) return Promise.resolve();
  return call('getToday').then(function (t) { gotToday(t); }).catch(function (e) { if (e.net) setOffline(true); else if (e.signin) wipe().then(function () { gate('email', 'Please sign in again.'); }); else toast(e.message, true); });
}
function gotToday(t) { today = t; cacheSet('getToday', t); badge(); if (view === 'today' && !state.matterId) drawToday(); }
function badge() { try { var n = late().length; n ? navigator.setAppBadge(n) : navigator.clearAppBadge(); } catch (e) {} }
function goHash(h) { var m = /^#m=(MAT-[A-Z0-9-]+)$/.exec(h || ''); if (m) { openMatter(m[1], 'steps'); return true; } return false; }
window.addEventListener('hashchange', function () { if (key) goHash(location.hash); else waitingHash = location.hash; });

/* ---------- Today ---------- */
function iso(n) { var d = new Date(); d.setDate(d.getDate() + n); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
function napping(s) { return s.snoozeUntil && s.snoozeUntil > iso(0); }
function late() { return today ? today.steps.filter(function (s) { return s.dueDate < iso(0) && !napping(s); }) : []; }
function word(n) { return n === 0 ? 'Today' : n === 1 ? 'Tomorrow' : n === -1 ? '1 day late' : n < 0 ? -n + ' days late' : n <= 14 ? 'In ' + n + ' days' : ''; }
function dueHtml(t) { if (!t.dueDate) return ''; var n = daysUntil(t.dueDate); return '<div class="t2-due ' + (n < 0 ? 'late' : n <= 3 ? 'soon' : '') + '">' + (word(n) || esc(fmtDate(t.dueDate))) + '<small>' + (word(n) ? esc(fmtDate(t.dueDate)).replace(/, \d{4}$/, '') + ' · ' : '') + (t.dueKind === 'Deadline' ? 'deadline' : 'target') + '</small></div>'; }
function https(u) { return /^https:\/\//i.test(u || '') ? u : ''; }
function how(t, open) { var l = String(t.instructions || '').split('\n').filter(Boolean); return l.length ? '<details class="t2-how"' + (open ? ' open' : '') + '><summary>How to do this</summary><ol>' + l.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol></details>' : ''; }
function acts(t) {
  var id = js(t.id);
  return '<div class="t2-a">' + (https(t.linkUrl) ? '<a class="t2-b p" target="_blank" rel="noopener" href="' + esc(t.linkUrl) + '">' + esc(t.linkLabel || 'Open link') + '</a>' : '') +
    (t.phone ? '<a class="t2-b" target="_self" href="tel:' + esc(t.phone.replace(/[^\d+]/g, '')) + '">Call ' + esc(t.phone) + '</a>' : '') +
    '<button class="t2-b g" onclick="MM.done(\'' + id + '\')">Done</button><button class="t2-b" onclick="MM.snooze(\'' + id + '\')">Later</button></div>';
}
function stepCard(s) {
  return '<div class="t2-card ' + (s.dueDate < iso(0) ? 'late' : '') + '"><div class="t2-top"><div><button class="t2-m" onclick="openMatter(\'' + js(s.matterId) + '\',\'steps\')">' + esc(s.matter) + '</button><div class="t2-t">' + esc(s.title) + '</div></div>' + dueHtml(s) + '</div>' +
    (s.details ? '<div class="t2-d">' + esc(s.details) + '</div>' : '') + how(s) + acts(s) + '</div>';
}
function matterCard(m) {
  var pct = m.total ? Math.round(m.done / m.total * 100) : 0, f = [];
  if (m.dueDate) f.push(['Finish by ' + fmtDate(m.dueDate) + (m.dueKind === 'Deadline' ? ' (deadline)' : ''), daysUntil(m.dueDate) < 0]);
  if (m.expiresOn) f.push([(daysUntil(m.expiresOn) < 0 ? 'Expired ' : 'Expires ') + fmtDate(m.expiresOn), daysUntil(m.expiresOn) < 8]);
  if (m.followUpDate) f.push(['Follow up ' + fmtDate(m.followUpDate), daysUntil(m.followUpDate) < 0]);
  if (m.stale) f.push(['Quiet for ' + m.quietDays + ' days', true]);
  return '<div class="t2-card"><button class="t2-m" style="font-size:15px;color:#101828;font-weight:750" onclick="openMatter(\'' + js(m.id) + '\',\'steps\')">' + esc(m.title) + '</button>' +
    '<div class="t2-bar"><i style="width:' + pct + '%"></i></div><div class="t2-d">' + m.done + ' of ' + m.total + ' steps done' + (m.next ? '. Next: ' + esc(m.next.title) : '') + (m.waitingOn ? '\nWaiting on: ' + esc(m.waitingOn) : '') + '</div>' +
    '<div class="t2-facts">' + f.map(function (x) { return '<span class="t2-f ' + (x[1] ? 'late' : '') + '">' + esc(x[0]) + '</span>'; }).join('') + '</div></div>';
}
function list(title, a, fn, max) { return a.length ? '<div class="t2-sec">' + title + '</div>' + a.slice(0, max || 99).map(fn).join('') : ''; }
function drawToday() {
  if ($('modalWrap').classList.contains('show') && view === 'today' && $('content').innerHTML) return;
  var st = (state.boot && state.boot.stats) || {}, h = new Date().toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' });
  var out = '<div class="t2-h"><div><h2>Today</h2><p>' + esc(h) + '</p></div><div class="t2-a"><button class="t2-b" onclick="MM.sync()">Refresh</button><button class="t2-b p" onclick="openMatterForm()">New matter</button></div></div>';
  if (offline) out += '<div class="t2-note t2-off">You\'re offline. This is the copy saved on this device' + (qLen() ? ', and ' + qLen() + ' change' + (qLen() > 1 ? 's' : '') + ' will sync later' : '') + '.</div>';
  if (installEvt) out += '<div class="t2-note">Put MatterMind on this device so it opens like any other app.<div class="t2-a"><button class="t2-b p" onclick="MM.install()">Install app</button></div></div>';
  if (canPush() && Notification.permission !== 'denied' && localStorage.getItem('mm.push') !== 'on') out += '<div class="t2-note">Pop-up alerts are off on this device. Turn them on to be told when something is due, late or sitting too long.<div class="t2-a"><button class="t2-b p" onclick="MM.alertsOn()">Turn on alerts</button></div></div>';
  if (!today) { $('content').innerHTML = out + '<div class="t2-card">Loading your matters…</div>'; return; }
  var t0 = iso(0), all = today.steps.filter(function (s) { return !napping(s); }), L = late();
  var first = all.filter(function (s) { return s.status !== 'Waiting' && (s.dueDate <= t0 || (s.isNext && s.dueDate <= iso(3))); });
  var soon = all.filter(function (s) { return first.indexOf(s) < 0 && s.dueDate <= iso(14); });
  var check = today.matters.filter(function (m) { return m.stale || (m.followUpDate && m.followUpDate <= t0); });
  out += '<div class="t2-counts"><div class="t2-c ' + (L.length ? 'hot' : '') + '"><b>' + L.length + '</b><span>Late</span></div><div class="t2-c warm"><b>' + all.filter(function (s) { return s.dueDate >= t0 && s.dueDate <= iso(7); }).length + '</b><span>Due in 7 days</span></div><div class="t2-c"><b>' + today.matters.filter(function (m) { return m.waitingOn; }).length + '</b><span>Waiting on someone</span></div><div class="t2-c ' + (check.length ? 'warm' : '') + '"><b>' + check.length + '</b><span>Need a check-in</span></div></div>';
  out += list('Do these first', first, stepCard, 12) + (first.length ? '' : '<div class="t2-card">Nothing is due right now.</div>');
  out += list('Check on these', check, matterCard) + list('Coming up', soon, stepCard, 12) + list(check.length ? 'Other open matters' : 'All open matters', today.matters.filter(function (m) { return check.indexOf(m) < 0; }), matterCard);
  out += '<div class="stats"><div class="stat"><div class="label">Active matters</div><div class="num">' + (st.activeMatters || 0) + '</div></div><div class="stat"><div class="label">Open tasks</div><div class="num">' + (st.openTasks || 0) + '</div></div><div class="stat overdue"><div class="label">Overdue tasks</div><div class="num">' + (st.overdueTasks || 0) + '</div></div><div class="stat"><div class="label">Documents organized</div><div class="num">' + (st.documents || 0) + '</div></div></div>';
  var y = window.scrollY; $('content').innerHTML = out; window.scrollTo(0, y);
}
window.showDashboard = function () { view = 'today'; state.matterId = null; state.bundle = null; $('topTitle').textContent = 'Today'; $('sidebar').classList.remove('open'); if (location.hash) history.replaceState(null, '', location.pathname); renderSidebar(); navOn('today'); $('content').innerHTML = ''; drawToday(); window.scrollTo(0, 0); };

/* ---------- a matter: Steps first ---------- */
var oMatter = window.renderMatter, oTab = window.renderTab, oMind = window.showMindClear;
window.openMatter = function (id, tab) {
  var same = state.matterId === id; view = 'matter'; navOn('');
  state.matterId = id; state.tab = tab || (same ? state.tab : 'steps'); if (!same) state.bundle = null;
  $('sidebar').classList.remove('open'); window.scrollTo(0, 0);
  function show(d) { if (state.matterId !== id || view !== 'matter') return; state.bundle = d; $('topTitle').textContent = d.matter.title; renderSidebar(); renderMatter(); setLoading(false); }
  cacheGet('getMatterBundle:' + id).then(function (c) {
    if (c && !state.bundle) show(c); else if (!c) setLoading(true);
    server('getMatterBundle', [id], show);
  });
};
window.renderMatter = function () { oMatter(); var t = document.querySelector('.tabs'); if (t) t.insertAdjacentHTML('afterbegin', tabBtn('steps', 'Steps')); };
window.renderTab = function () { if (state.tab === 'steps') $('tabContent').innerHTML = stepsTab(); else oTab(); };
window.showMindClear = function () { view = 'mind'; navOn('mind'); $('sidebar').classList.remove('open'); oMind(); };
function stepSort(a, b) { return (Number(a.stepNo) || 999) - (Number(b.stepNo) || 999) || (a.dueDate || '9999').localeCompare(b.dueDate || '9999') || String(a.createdAt).localeCompare(String(b.createdAt)); }
function stepsTab() {
  var b = state.bundle, m = b.matter, ts = b.tasks.slice().sort(stepSort), done = ts.filter(function (t) { return t.status === 'Completed'; }).length, pct = ts.length ? Math.round(done / ts.length * 100) : 0, seen = false;
  var out = '<div class="t2-card"><div class="t2-t">Where this stands</div><div class="t2-bar"><i style="width:' + pct + '%"></i></div><div class="t2-d">' + done + ' of ' + ts.length + ' steps done' + (m.waitingOn ? '\nWaiting on: ' + esc(m.waitingOn) : '') + '</div><div class="t2-facts">' +
    [[m.dueDate, 'Finish by ', m.dueKind === 'Deadline' ? ' (deadline)' : ' (target)'], [m.expiresOn, 'Expires ', ''], [m.followUpDate, 'Follow up ', '']].filter(function (x) { return x[0]; }).map(function (x) { return '<span class="t2-f ' + (daysUntil(x[0]) < 0 ? 'late' : '') + '">' + x[1] + esc(fmtDate(x[0])) + x[2] + '</span>'; }).join('') + '</div>' +
    '<div class="t2-a"><button class="t2-b p" onclick="MM.note()">Add an update</button><button class="t2-b" onclick="MM.follow()">Set follow-up</button>' + (https(m.chatUrl) ? '<a class="t2-b" target="_blank" rel="noopener" href="' + esc(m.chatUrl) + '">Open the chat</a>' : '') + '<button class="t2-b" onclick="MM.ask()">Get help from Claude</button></div></div>';
  out += '<div class="t2-h" style="margin-top:16px"><div class="t2-sec" style="margin:0">Step by step</div><button class="t2-b" onclick="openTaskForm()">Add a step</button></div>';
  if (!ts.length) out += '<div class="t2-card">No steps yet. Add one, or tap <b>Get My Next Steps</b> above to have a plan written.</div>';
  ts.forEach(function (t, i) {
    var d = t.status === 'Completed', now = !d && !seen && t.status !== 'Waiting'; if (now) seen = true;
    out += '<div class="t2-card ' + (!d && t.dueDate && t.dueDate < iso(0) ? 'late' : '') + '"><div class="st ' + (d ? 'done' : now ? '' : 'later') + '"><div class="st-n">' + (d ? '✓' : i + 1) + '</div><div><div class="t2-top"><div class="t2-t">' + esc(t.title) + '</div>' + (d ? '' : dueHtml(t)) + '</div>' +
      (t.details ? '<div class="t2-d">' + esc(t.details) + '</div>' : '') + (t.waitingOn && !d ? '<div class="t2-d"><b>Waiting on:</b> ' + esc(t.waitingOn) + '</div>' : '') +
      ((t.expiresOn || napping(t)) && !d ? '<div class="t2-facts">' + (t.expiresOn ? '<span class="t2-f ' + (daysUntil(t.expiresOn) < 8 ? 'late' : '') + '">Expires ' + esc(fmtDate(t.expiresOn)) + '</span>' : '') + (napping(t) ? '<span class="t2-f">Reminders paused until ' + esc(fmtDate(t.snoozeUntil)) + '</span>' : '') + '</div>' : '') +
      (d ? '<div class="t2-a"><button class="t2-b" onclick="MM.undo(\'' + js(t.id) + '\')">Not done</button></div>' : how(t, now) + acts(t).replace(/<\/div>$/, '<button class="t2-b" onclick="openTaskForm(\'' + js(t.id) + '\')">Edit</button></div>')) + '</div></div></div>';
  });
  return out;
}

/* ---------- forms: the original fields plus the new ones ---------- */
var oTaskForm = window.openTaskForm, oMatterForm = window.openMatterForm;
function field(l, h) { return '<div class="field"><label>' + l + '</label>' + h + '</div>'; }
function kind(id, v) { return field('That date is a', '<select id="' + id + '"><option value="Target">Target I set</option><option value="Deadline"' + (v === 'Deadline' ? ' selected' : '') + '>Real deadline</option></select>'); }
window.openTaskForm = function (id) {
  var t = (id && state.bundle.tasks.find(function (x) { return x.id === id; })) || {}; oTaskForm(id);
  $('modalBody').insertAdjacentHTML('beforeend', '<div class="form-row">' + field('Step number', '<input id="t_step" type="number" min="1" value="' + esc(t.stepNo || (id ? '' : state.bundle.tasks.length + 1)) + '">') + kind('t_kind', t.dueKind) + '</div>' +
    field('How to do it, one line per step', '<textarea id="t_how">' + esc(t.instructions || '') + '</textarea>') +
    '<div class="form-row">' + field('Link', '<input id="t_link" type="url" placeholder="https://" value="' + esc(t.linkUrl || '') + '">') + field('Link name', '<input id="t_linkl" value="' + esc(t.linkLabel || '') + '">') + '</div>' +
    '<div class="form-row">' + field('Phone', '<input id="t_phone" type="tel" value="' + esc(t.phone || '') + '">') + field('Expires on', '<input id="t_exp" type="date" value="' + esc(dateInput(t.expiresOn)) + '">') + '</div>' + field('Waiting on', '<input id="t_wait" value="' + esc(t.waitingOn || '') + '">'));
};
window.submitTask = function (id) {
  var d = { id: id, matterId: state.matterId, title: val('t_title'), details: val('t_details'), sectionId: val('t_section'), status: val('t_status'), priority: val('t_priority'), dueDate: val('t_due'), reminderEmail: val('t_email'), reminderDate: val('t_reminder'),
    stepNo: val('t_step'), dueKind: val('t_kind'), instructions: val('t_how'), linkUrl: val('t_link'), linkLabel: val('t_linkl'), phone: val('t_phone'), expiresOn: val('t_exp'), waitingOn: val('t_wait') };
  if (!d.title) return toast('Enter the step first.', true);
  var tab = state.tab === 'tasks' ? 'tasks' : 'steps'; setLoading(true);
  server('saveTask', [d], function () { setLoading(false); closeModal(); toast('Step saved.', false, true); after(tab); });
};
window.openMatterForm = function (id) {
  var m = (id && ((state.boot.matters || []).find(function (x) { return x.id === id; }) || (state.bundle && state.bundle.matter))) || {}; oMatterForm(id);
  $('f_due').closest('.field').insertAdjacentHTML('afterend', '<div class="form-row">' + kind('f_kind', m.dueKind) + field('Expires on', '<input id="f_exp" type="date" value="' + esc(dateInput(m.expiresOn)) + '">') + '</div><div class="form-row">' + field('Waiting on', '<input id="f_wait" value="' + esc(m.waitingOn || '') + '">') + field('Follow up on', '<input id="f_follow" type="date" value="' + esc(dateInput(m.followUpDate)) + '">') + '</div><label class="sw2"><input type="checkbox" id="f_priv"' + (m.isPrivate ? ' checked' : '') + '>Keep details out of pop-up alerts</label>');
};
window.submitMatter = function (id) {
  var d = { id: id, title: val('f_title'), category: val('f_category'), goal: val('f_goal'), desiredResult: val('f_result'), agency: val('f_agency'), referenceNo: val('f_ref'), status: val('f_status'), priority: val('f_priority'), dueDate: val('f_due'), notes: val('f_notes'),
    dueKind: val('f_kind'), expiresOn: val('f_exp'), waitingOn: val('f_wait'), followUpDate: val('f_follow'), isPrivate: $('f_priv').checked };
  if (!d.title) return toast('Enter a matter name.', true);
  setLoading(true);
  server('saveMatter', [d], function (s) { setLoading(false); closeModal(); toast('Matter saved.', false, true); reloadBootstrap(function () { openMatter(s.id, 'steps'); }); loadToday(); });
};
function after(tab) { if (state.matterId) { if (offline) renderMatter(); else openMatter(state.matterId, tab || state.tab); } else drawToday(); loadToday(); }

/* ---------- Mind Clear now saves ---------- */
var mcT;
function mcPack() { return JSON.stringify({ tasks: MC.tasks, shapes: MC.shapes, counter: MC.counter }); }
window.mcSave = function () { var s = mcPack(); cacheSet('getMindClear', s); clearTimeout(mcT); mcT = setTimeout(function () { server('saveMindClear', [s]); }, 1500); };
window.mcLoad = function (cb) {
  server('getMindClear', [], function (s) { try { var o = JSON.parse(s || '{}'); MC.tasks = o.tasks || []; MC.shapes = o.shapes || []; MC.counter = o.counter || 0; } catch (e) {} if (view === 'mind') cb(); });
};

/* ---------- alerts and install ---------- */
var installEvt = null;
window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); installEvt = e; if (key && view === 'today') drawToday(); });
window.addEventListener('appinstalled', function () { installEvt = null; if (key && view === 'today') drawToday(); });
function canPush() { return 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window; }
function subscribe() {
  return Promise.all([navigator.serviceWorker.ready, call('getPushKey')]).then(function (x) {
    var want = x[1], reg = x[0], bytes = un64(want.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((want.length + 3) % 4));
    return reg.pushManager.getSubscription().then(function (s) {
      var k = s && s.options && s.options.applicationServerKey;
      if (s && k && b64(k) !== b64(bytes)) return s.unsubscribe().then(function () { return null; });
      return s;
    }).then(function (s) { return s || reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: bytes }); });
  }).then(function (s) { return call('savePush', [{ endpoint: s.endpoint }]); }).then(function () { localStorage.setItem('mm.push', 'on'); });
}
function refreshPush() { if (canPush() && Notification.permission === 'granted' && localStorage.getItem('mm.push') === 'on') subscribe().catch(function () {}); }
function settingsMore() {
  var p = Notification_(); modal('Alerts and this device', '<div class="t2-card">Loading…</div>');
  server('getNotifyPrefs', [], function (n) {
    server('listDevices', [], function (ds) {
      var hrs = ''; for (var i = 0; i < 24; i++) hrs += '<option value="' + i + '">' + (i % 12 || 12) + (i < 12 ? ' AM' : ' PM') + '</option>';
      function sw(k, l) { return '<label class="sw2"><input type="checkbox" data-k="' + k + '"' + (n[k] ? ' checked' : '') + '>' + l + '</label>'; }
      $('modalBody').innerHTML = '<div class="t2-note">' + p + '</div><div class="t2-sec" style="margin-top:0">Tell me when</div>' + sw('due', 'A step or deadline is coming due or late') + sw('expires', 'Something is about to expire') + sw('followup', "It's time to follow up") + sw('stale', 'A matter has been sitting too long') + sw('hide', 'Hide details of private matters on the lock screen') +
        '<div class="form-row" style="margin-top:8px">' + field('Quiet from', '<select id="nFrom">' + hrs + '</select>') + field('Until', '<select id="nTo">' + hrs + '</select>') + '</div>' +
        '<div class="t2-sec">Signed-in devices</div>' + ds.map(function (d) { return '<div class="t2-top" style="padding:7px 0"><div class="t2-d" style="margin:0"><b>' + esc(d.label) + (d.mine ? ' (this one)' : '') + '</b>\nLast used ' + esc(fmtDate(d.lastSeenAt)) + (d.alerts ? ' · alerts on' : ' · alerts off') + '</div>' + (d.mine ? '' : '<button class="t2-b" onclick="MM.revoke(\'' + js(d.id) + '\')">Sign out</button>') + '</div>'; }).join('') +
        '<div class="t2-a"><button class="t2-b" onclick="MM.lock()">Lock now</button><button class="t2-b" onclick="MM.signOut()">Sign out this device</button></div>';
      $('nFrom').value = n.from; $('nTo').value = n.to;
      $('modalFoot').innerHTML = '<button class="btn" onclick="closeModal()">Close</button><button class="btn primary" onclick="MM.savePrefs()">Save</button>';
    });
  });
}
function Notification_() {
  if (!canPush()) return /iPhone|iPad/.test(navigator.userAgent) ? 'On iPhone, first tap Share, then Add to Home Screen. Open MatterMind from that icon and come back here to turn on alerts.' : "This browser can't show pop-up alerts. Open MatterMind in Chrome.";
  if (Notification.permission === 'denied') return 'Alerts are blocked for this app. In your phone or browser settings, allow notifications for MatterMind, then come back.';
  return localStorage.getItem('mm.push') === 'on' ? 'Pop-up alerts are on for this device.<div class="t2-a"><button class="t2-b" onclick="MM.test()">Send a test alert</button></div>' : 'Pop-up alerts are off on this device.<div class="t2-a"><button class="t2-b p" onclick="MM.alertsOn()">Turn on alerts</button></div>';
}

/* ---------- buttons ---------- */
function stepById(id) { return (state.bundle && state.bundle.tasks.find(function (t) { return t.id === id; })) || (today && today.steps.find(function (t) { return t.id === id; })); }
function status(id, s, msg) { server('setTaskStatus', [id, s], function () { if (today && s === 'Completed') today.steps = today.steps.filter(function (x) { return x.id !== id; }); toast(msg, false, true); after('steps'); }); }
window.MM = {
  done: function (id) { status(id, 'Completed', 'Step done.'); },
  undo: function (id) { status(id, 'Open', 'Moved back to open.'); },
  snooze: function (id) {
    var t = stepById(id); if (!t) return;
    modal('Remind me later', '<div class="t2-d" style="margin-bottom:10px">' + esc(t.title) + (t.dueKind === 'Deadline' ? '\nThe deadline stays ' + esc(fmtDate(t.dueDate)) + '. Only the reminders pause.' : '') + '</div><div class="t2-a">' + [['Tomorrow', 1], ['In 3 days', 3], ['In a week', 7]].map(function (x) { return '<button class="t2-b" onclick="MM.snoozeTo(\'' + js(id) + '\',\'' + iso(x[1]) + '\')">' + x[0] + '</button>'; }).join('') + '</div>' + field('Or pick a date', '<input type="date" id="zDate" min="' + iso(1) + '">'),
      '<button class="btn" onclick="closeModal()">Cancel</button><button class="btn primary" onclick="MM.snoozeTo(\'' + js(id) + '\',val(\'zDate\'))">Save</button>');
  },
  snoozeTo: function (id, d) { if (!d) return toast('Pick a date.', true); server('snoozeTask', [id, d], function () { closeModal(); toast('I\'ll remind you ' + fmtDate(d) + '.', false, true); after('steps'); }); },
  note: function () { modal('Add an update', field('What happened?', '<textarea id="nText" placeholder="Example: Called the office. They said the form is due Friday."></textarea>'), '<button class="btn" onclick="closeModal()">Cancel</button><button class="btn primary" onclick="MM.saveNote()">Save</button>'); },
  saveNote: function () { var v = val('nText').trim(); if (!v) return toast('Write the update first.', true); server('addMatterNote', [state.matterId, v, 'Update'], function () { closeModal(); toast('Update saved.', false, true); after('steps'); }); },
  follow: function () { var m = state.bundle.matter; modal('Set a follow-up', field('Who or what are you waiting on?', '<input id="wWho" value="' + esc(m.waitingOn || '') + '">') + field('Remind me on', '<input id="wDate" type="date" value="' + esc(dateInput(m.followUpDate) || iso(3)) + '">'), '<button class="btn" onclick="closeModal()">Cancel</button><button class="btn primary" onclick="MM.saveFollow()">Save</button>'); },
  saveFollow: function () { server('setFollowUp', [state.matterId, val('wDate'), val('wWho')], function () { closeModal(); toast('Follow-up saved.', false, true); after('steps'); }); },
  ask: function () {
    var b = state.bundle, n = b.tasks.filter(function (t) { return t.status !== 'Completed'; }).sort(stepSort)[0];
    var s = 'Help me with my MatterMind matter "' + b.matter.title + '"' + (n ? '. The next step is: ' + n.title + (n.details ? ' (' + n.details + ')' : '') : '') + '. When something changes, update MatterMind for me.';
    navigator.clipboard.writeText(s).then(function () { modal('Ask Claude', '<div class="t2-d">The request is copied. Open Claude and paste it.\n\n' + esc(s) + '</div>', '<button class="btn" onclick="closeModal()">Close</button><a class="t2-b p" target="_blank" rel="noopener" href="' + esc(https(b.matter.chatUrl) || 'https://claude.ai/new') + '">Open Claude</a>'); }).catch(function () { toast('Copying is blocked in this browser.', true); });
  },
  sync: function () { setLoading(true); (qLen() ? flush() : Promise.resolve()).then(function () { server('syncNow', [], function (r) { setLoading(false); gotToday(r.today); toast(r.applied ? r.applied + ' update' + (r.applied > 1 ? 's' : '') + ' came in from your chats.' : 'Up to date.', false, true); reloadBootstrap(); }); }); },
  install: function () { if (installEvt) { installEvt.prompt(); installEvt.userChoice.finally(function () { installEvt = null; drawToday(); }); } },
  alertsOn: function () { Notification.requestPermission().then(function (p) { if (p !== 'granted') return toast('Alerts were not allowed. You can allow them in settings.', true); setLoading(true); return subscribe().then(function () { return call('sendTestPush'); }).then(function () { setLoading(false); closeModal(); toast('Alerts are on. A test is on its way.', false, true); if (view === 'today') drawToday(); }); }).catch(function (e) { setLoading(false); toast('Alerts could not be turned on: ' + e.message, true); }); },
  test: function () { server('sendTestPush', [], function () { toast('Test sent. It should pop up in a few seconds.', false, true); }); },
  savePrefs: function () { var o = { from: Number(val('nFrom')), to: Number(val('nTo')) }; document.querySelectorAll('#modalBody [data-k]').forEach(function (c) { o[c.dataset.k] = c.checked; }); server('saveNotifyPrefs', [o], function () { closeModal(); toast('Saved.', false, true); }); },
  revoke: function (id) { server('revokeDevice', [id], function () { toast('Signed out that device.', false, true); settingsMore(); }); },
  lock: lock, alerts: settingsMore,
  signOut: function () { if (!confirm('Sign out of MatterMind on this device?')) return; var f = function () { localStorage.removeItem('mm.push'); wipe().then(function () { location.reload(); }); }; call('revokeDevice', ['']).then(f, f); }
};

/* ---------- menus ---------- */
function nav() {
  if ($('nav2')) return;
  document.body.insertAdjacentHTML('beforeend', '<nav class="nav2" id="nav2" aria-label="Main"><button data-n="today"><span>⌂</span>Today</button><button data-n="matters"><span>☰</span>Matters</button><button data-n="add"><span>＋</span>New</button><button data-n="mind"><span>◈</span>Mind Clear</button><button data-n="alerts"><span>🔔</span>Alerts</button></nav>');
  $('nav2').onclick = function (e) { var b = e.target.closest('button'); if (!b) return; if (b.dataset.n !== 'matters') $('sidebar').classList.remove('open'); ({ today: showDashboard, matters: toggleSidebar, add: function () { openMatterForm(); }, mind: showMindClear, alerts: settingsMore })[b.dataset.n](); };
  document.addEventListener('click', function (e) { // tapping anything else closes the side menu
    var sb = $('sidebar'); if (!sb.classList.contains('open')) return;
    if (!sb.contains(e.target) ? !e.target.closest('#nav2,.mobile-toggle') : e.target.closest('button')) sb.classList.remove('open');
  }, true);
  var f = document.querySelector('.side-footer'); f.insertAdjacentHTML('afterbegin', '<button onclick="MM.alerts()">🔔 Alerts and devices</button>');
  document.querySelectorAll('.side-footer button').forEach(function (b) { if (/Dashboard/.test(b.textContent)) b.textContent = '⌂ Today'; });
}
function navOn(n) { document.querySelectorAll('#nav2 button').forEach(function (b) { b.classList.toggle('on', b.dataset.n === n); }); }

if ('serviceWorker' in navigator) {
  var had = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('sw.js').catch(function () {});
  navigator.serviceWorker.addEventListener('controllerchange', function () { if (had && key) toast('MatterMind was updated. The new version loads next time you open it.', false, true); had = true; });
  navigator.serviceWorker.addEventListener('message', function (e) { if (e.data && e.data.go) { if (key) goHash(e.data.go) || showDashboard(); else waitingHash = e.data.go; } if (e.data && e.data.fresh && key) loadToday(); });
}
})();
