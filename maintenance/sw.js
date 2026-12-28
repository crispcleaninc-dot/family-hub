/* Property Maintenance & Grounds - service worker. Keeps the app on the device so it opens offline. */
try { importScripts('notify-sw.js'); } catch (e) {}
var SHELL = 'pmg-shell-v13';
var FILES = ['./', './index.html', './guide.js', './manifest.webmanifest', './img/gu10.jpg', './img/appl25.jpg', './img/ceiling.jpg', './img/valve.jpg', './img/ledlight.jpg', './notify.js', './notify-sw.js', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', '../samsung-guard.js'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(SHELL).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k.indexOf('pmg-') === 0 && k !== SHELL; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) {
  var req = e.request; if (req.method !== 'GET') return;
  var url = new URL(req.url); if (url.origin !== self.location.origin) return;
  e.respondWith(fetch(req).then(function (r) { if (r && r.ok) { var cp = r.clone(); caches.open(SHELL).then(function (c) { c.put(req, cp); }); } return r; })
    .catch(function () { return caches.match(req, { ignoreSearch: true }).then(function (m) { return m || caches.match('./index.html'); }); }));
});
