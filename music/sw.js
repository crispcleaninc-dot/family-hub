/* Our Music Catalog - service worker. Keeps the app on the device so it opens offline; songs it has played stay saved. */
var SHELL = 'om-shell-v1', MEDIA = 'om-media-v1';
var FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(SHELL).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k.indexOf('om-') === 0 && k !== SHELL && k !== MEDIA; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) {
  var req = e.request; if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (/\.(mp3|wav|m4a)$/i.test(url.pathname)) { /* songs: device copy first */
    e.respondWith(caches.open(MEDIA).then(function (c) { return c.match(req).then(function (m) { return m || fetch(req).then(function (r) { if (r && r.ok && r.status === 200) c.put(req, r.clone()); return r; }); }); }));
    return;
  }
  if (url.origin !== self.location.origin && !/streamsafe\.json$/.test(url.pathname)) return;
  e.respondWith(fetch(req).then(function (r) { if (r && r.ok) { var cp = r.clone(); caches.open(SHELL).then(function (c) { c.put(req, cp); }); } return r; })
    .catch(function () { return caches.match(req, { ignoreSearch: true }).then(function (m) { return m || caches.match('./index.html'); }); }));
});
