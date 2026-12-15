/* MatterMind service worker: opens offline and shows alerts, even when the app is closed. */
var SHELL = 'mm-shell-v3';
var FILES = ['./', './index.html', './app2.js', './app2.css', './config.js', './manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', '../samsung-guard.js'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(SHELL).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (n) { return n.indexOf('mm-') === 0 && n !== SHELL; }).map(function (n) { return caches.delete(n); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== self.location.origin) return;
  e.respondWith(fetch(e.request).then(function (r) { if (r && r.ok) { var c = r.clone(); caches.open(SHELL).then(function (s) { s.put(e.request, c); }); } return r; })
    .catch(function () { return caches.match(e.request, { ignoreSearch: true }).then(function (m) { return m || caches.match('./index.html'); }); }));
});
function device() { return new Promise(function (ok) { var r = indexedDB.open('mattermind', 1); r.onupgradeneeded = function () { r.result.createObjectStore('kv'); }; r.onerror = function () { ok(null); }; r.onsuccess = function () { var q = r.result.transaction('kv').objectStore('kv').get('push'); q.onsuccess = function () { r.result.close(); ok(q.result || null); }; q.onerror = function () { ok(null); }; }; }); }
/* The push itself is empty. The words are fetched straight from her own server. */
self.addEventListener('push', function (e) {
  function show(a) { return self.registration.showNotification(a.title, { body: a.body, tag: a.id, icon: 'icon-192.png', badge: 'icon-192.png', requireInteraction: a.kind === 'late' || a.kind === 'expires', data: { go: a.matterId ? '#m=' + a.matterId : '#' } }); }
  var plain = { id: 'mm', title: 'MatterMind', body: 'Something needs your attention. Tap to open.' };
  e.waitUntil(device().then(function (d) {
    if (!d) return show(plain);
    return fetch(d.relay, { method: 'POST', body: JSON.stringify({ a: 'pull', t: d.t }), credentials: 'omit' }).then(function (r) { return r.json(); }).then(function (j) {
      var l = (j && j.alerts) || []; if (!l.length) return show(plain);
      if (l.length <= 3) return Promise.all(l.map(show));
      return show({ id: 'mm-many', kind: 'late', title: l.length + ' things need you', body: l.slice(0, 4).map(function (a) { return a.title === 'MatterMind' ? a.body.replace(' Tap to open.', '') : a.title; }).join('\n') });
    }).catch(function () { return show(plain); });
  }).then(function () { return self.clients.matchAll({ type: 'window' }); }).then(function (w) { w.forEach(function (c) { c.postMessage({ fresh: 1 }); }); }));
});
self.addEventListener('notificationclick', function (e) {
  e.notification.close(); var go = (e.notification.data || {}).go || '#';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(function (w) {
    var c = w.find(function (x) { return x.url.indexOf(self.registration.scope) === 0; });
    if (c) { c.postMessage({ go: go }); return c.focus(); }
    return self.clients.openWindow('./' + go);
  }));
});
