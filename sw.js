/* Offline copy for the GitHub Pages site. Pages and data: network first, so updates show at once,
   falling back to the cached copy offline. Fonts and icons: cache first. Bump VERSION to drop old caches.
   Museum photos: network first, with a copy kept for offline use in a separate cache that survives
   version bumps, capped at IMG_MAX. Most museum hosts send no CORS headers, so those copies are opaque. */
const VERSION = 'shinogi-v174', IMG = 'shinogi-img', IMG_MAX = 240;
const PHOTO_HOST = /(^|\.)(wikimedia\.org|metmuseum\.org|colbase\.nich\.go\.jp|fujibi\.or\.jp)$/;
const CORE = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon.svg', 'icons/icon-192.png', 'icons/icon-512.png',
  ...['features', 'schools', 'smiths', 'books', 'ref', 'lineage', 'aliases', 'st/index', 'fittings', 'images', 'geo'].map(f => `data/${f}.json`)];
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting())));
/* the full story file is large and only search or an offline visit needs it: the page asks for it once settled.
   A new version keeps the old copy until then, so there is no gap offline. */
const STORIES = 'data/stories.json';
const keepStories = () => caches.match(STORIES).then(hit => hit && caches.open(VERSION).then(c => c.match(STORIES).then(have => have || c.put(STORIES, hit)))).catch(() => {});
let warmed = false;
self.addEventListener('message', e => { if (e.data === 'stories' && !warmed) { warmed = true; e.waitUntil(caches.open(VERSION).then(c => c.add(STORIES)).catch(() => { warmed = false })) } });
self.addEventListener('activate', e => e.waitUntil(keepStories().then(() => caches.keys()).then(ks => Promise.all(ks.filter(k => k !== VERSION && k !== IMG).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url), font = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (PHOTO_HOST.test(u.hostname) && r.destination === 'image') {
    e.respondWith(fetch(r).then(res => {
      if (res.ok || res.type === 'opaque') { const c = res.clone(); e.waitUntil(caches.open(IMG).then(k => k.put(r, c).then(() => k.keys()).then(ks => Promise.all(ks.slice(0, Math.max(0, ks.length - IMG_MAX)).map(q => k.delete(q)))))) }
      return res;
    }).catch(() => caches.match(r, { cacheName: IMG }).then(hit => hit || Response.error())));
    return;
  }
  if (u.origin !== location.origin && !font) return;
  if (font || u.pathname.includes('/icons/')) {
    e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => { const c = res.clone(); caches.open(VERSION).then(k => k.put(r, c)); return res })));
    return;
  }
  e.respondWith(fetch(r).then(res => { if (res.ok) { const c = res.clone(); caches.open(VERSION).then(k => k.put(r, c)) } return res })
    .catch(() => caches.match(r, { ignoreSearch: true }).then(hit => hit || (r.mode === 'navigate' ? caches.match('index.html') : Response.error()))));
});
