// Service worker Data Librairie : appli rapide et utilisable hors connexion
const V = 'dl-202612010951', CORE = V + '-core', PAGES = V + '-pages', IMG = V + '-img';
const PRE = ['/', '/index.html', '/hors-ligne.html', '/en/hors-ligne.html', '/ar/hors-ligne.html', '/menu.html', '/en/menu.html', '/ar/menu.html',
  '/config.js', '/manifest.webmanifest', '/img/app/icon-any-192.png', '/img/logo-entete2.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CORE).then(c => Promise.all(PRE.map(u => c.add(u).catch(() => {})))).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => !k.startsWith(V)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
async function trim(name, max) { const c = await caches.open(name), ks = await c.keys(); for (let i = 0; i < ks.length - max; i++) await c.delete(ks[i]); }
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/video/')) return;
  if (r.mode === 'navigate' || (r.headers.get('accept') || '').includes('text/html')) {
    // pages : réseau d'abord (prix à jour), copie de secours hors connexion
    e.respondWith(fetch(r).then(res => { const cp = res.clone(); caches.open(PAGES).then(c => c.put(r, cp)).then(() => trim(PAGES, 80)); return res; })
      .catch(async () => (await caches.match(r)) || (await caches.match((u.pathname.startsWith('/ar/') ? '/ar' : u.pathname.startsWith('/en/') ? '/en' : '') + '/hors-ligne.html'))));
    return;
  }
  if (u.pathname.startsWith('/img/')) {
    // images : cache d'abord, mise à jour en arrière-plan
    e.respondWith(caches.open(IMG).then(async c => {
      const hit = await c.match(r);
      const net = fetch(r).then(res => { if (res.ok) { c.put(r, res.clone()); trim(IMG, 400); } return res; }).catch(() => hit);
      return hit || net;
    }));
    return;
  }
  // CSS, JS, polices : cache d'abord (versionnés)
  e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(CORE).then(c => c.put(r, cp)); } return res; })));
});
