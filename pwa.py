# Application mobile : PWA (manifeste, service worker, hors-ligne) + lien avec l'appli Android (TWA)
import json, os, shutil

APP_ID = "com.datalibrairie.app"   # identifiant Android / Play Store
# Empreintes SHA-256 des clés qui signent l'appli Android.
# 1) clé d'envoi (upload) créée pour vous ; 2) ajoutez ici la clé « App signing » donnée par la Play Console.
SHA256 = [
    "26:FF:0F:DA:DE:46:B1:27:8E:9D:74:7D:67:B1:34:FE:0B:73:61:3F:E6:0B:08:EA:53:21:6A:31:34:F6:B4:D4",
]
THEME, BG = "#0b2545", "#fbf8f1"

NAV = {  # barre de navigation du bas (téléphone / appli)
    "fr": dict(home="Accueil", cats="Rayons", search="Chercher", cart="Panier", wa="WhatsApp"),
    "en": dict(home="Home", cats="Aisles", search="Search", cart="Cart", wa="WhatsApp"),
    "ar": dict(home="الرئيسية", cats="الأقسام", search="بحث", cart="السلة", wa="واتساب"),
}
OFF = {
    "fr": ("Vous êtes hors ligne", "Vérifiez votre connexion Internet, puis réessayez. Vous pouvez aussi nous écrire sur WhatsApp dès que la connexion revient.", "Réessayer"),
    "en": ("You are offline", "Check your Internet connection and try again. You can also message us on WhatsApp once you are back online.", "Try again"),
    "ar": ("أنت غير متصل بالإنترنت", "تحقق من اتصالك بالإنترنت ثم أعد المحاولة. يمكنك أيضاً مراسلتنا عبر واتساب عند عودة الاتصال.", "إعادة المحاولة"),
}

def head_tags(root):
    return (f'<link rel="manifest" href="{root}manifest.webmanifest"><meta name="theme-color" content="{THEME}">'
            f'<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">'
            f'<meta name="apple-mobile-web-app-title" content="Data Librairie"><link rel="apple-touch-icon" href="{root}img/app/icon-any-192.png">')

def bottom_nav(L, root, ic, wa_href, active=""):
    t = NAV[L]
    def item(href, icon, label, key, extra=""):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a class="appnav__i" href="{href}"{cur}{extra}>{ic(icon, 22)}<span>{label}</span></a>'
    return ('<nav class="appnav" aria-label="Navigation">'
            + item(f"{root}{'' if L == 'fr' else L + '/'}index.html", "home2", t["home"], "home")
            + f'<button class="appnav__i" type="button" data-drawer-open>{ic("grid", 22)}<span>{t["cats"]}</span></button>'
            + item("recherche.html", "search", t["search"], "search")
            + f'<a class="appnav__i" href="panier.html">{ic("cart", 22)}<b class="appnav__badge" data-cart-count hidden>0</b><span>{t["cart"]}</span></a>'
            + f'<a class="appnav__i appnav__i--wa js-wa" href="{wa_href}" target="_blank" rel="noopener">{ic("whatsapp", 22)}<span>{t["wa"]}</span></a>'
            + '</nav>')

def write_all(OUT, BASE, version, langs, page_shell):
    # icônes
    dst = os.path.join(OUT, "img", "app"); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(BASE, "app", "icons")):
        if f.startswith("icon-"): shutil.copy(os.path.join(BASE, "app", "icons", f), dst)
    # manifeste
    man = {
        "id": "/", "name": "Data Librairie digitale", "short_name": "Data Librairie",
        "description": "Papeterie, livres, fournitures et services digitaux à Marrakech — commandez facilement.",
        "lang": "fr", "dir": "auto", "start_url": "/?source=app", "scope": "/", "display": "standalone",
        "orientation": "portrait", "theme_color": THEME, "background_color": BG, "categories": ["shopping", "books", "education"],
        "icons": [
            {"src": "/img/app/icon-any-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "/img/app/icon-any-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "/img/app/icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
            {"src": "/img/app/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
        "shortcuts": [
            {"name": "Boutique", "url": "/boutique.html?source=app", "icons": [{"src": "/img/app/icon-any-192.png", "sizes": "192x192"}]},
            {"name": "Mon panier", "url": "/panier.html?source=app", "icons": [{"src": "/img/app/icon-any-192.png", "sizes": "192x192"}]},
            {"name": "Services digitaux", "url": "/services.html?source=app", "icons": [{"src": "/img/app/icon-any-192.png", "sizes": "192x192"}]}],
        "related_applications": [{"platform": "play", "id": APP_ID}], "prefer_related_applications": False,
    }
    open(os.path.join(OUT, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps(man, ensure_ascii=False, indent=1))
    # pages hors-ligne
    for L in langs:
        h, p, b = OFF[L]
        page_shell(L, "hors-ligne.html", h,
                   f'<div class="container page-wrap notfound"><p class="notfound__code">⌁</p><h1 class="page-title">{h}</h1><p>{p}</p>'
                   f'<a class="btn btn--primary" href="index.html" onclick="location.reload();return false">{b}</a></div>')
    # service worker
    sw = SW.replace("__V__", version)
    open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8").write(sw)
    # lien site ↔ appli Android (Digital Asset Links)
    os.makedirs(os.path.join(OUT, ".well-known"), exist_ok=True)
    al = [{"relation": ["delegate_permission/common.handle_all_urls"],
           "target": {"namespace": "android_app", "package_name": APP_ID, "sha256_cert_fingerprints": SHA256}}]
    open(os.path.join(OUT, ".well-known", "assetlinks.json"), "w").write(json.dumps(al, indent=1))

SW = r"""// Service worker Data Librairie : appli rapide et utilisable hors connexion
const V = 'dl-__V__', CORE = V + '-core', PAGES = V + '-pages', IMG = V + '-img';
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
"""

CSS = """
/* ===== Application mobile : barre de navigation du bas ===== */
.appnav { display: none; }
@media (max-width: 900px) {
  .appnav { display: grid; grid-template-columns: repeat(5, 1fr); position: fixed; left: 0; right: 0; bottom: 0; z-index: 120;
    background: rgba(255,255,255,.96); backdrop-filter: saturate(1.4) blur(12px); -webkit-backdrop-filter: saturate(1.4) blur(12px);
    border-top: 1px solid #e6e9ef; padding: 6px 4px calc(6px + env(safe-area-inset-bottom)); box-shadow: 0 -8px 24px -16px rgba(11,37,69,.35); }
  .appnav__i { position: relative; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 6px 2px; border: 0; background: none;
    color: #5b6778; font: 600 11px/1.2 inherit; text-decoration: none; border-radius: 12px; cursor: pointer; -webkit-tap-highlight-color: transparent; }
  .appnav__i svg { transition: transform .2s; }
  .appnav__i:active svg { transform: scale(.88); }
  .appnav__i[aria-current="page"] { color: #0b2545; }
  .appnav__i[aria-current="page"]::before { content: ""; position: absolute; top: -6px; width: 26px; height: 3px; border-radius: 0 0 3px 3px; background: #f7c714; }
  .appnav__i--wa { color: #1f8a43; }
  .appnav__badge { position: absolute; top: 2px; left: calc(50% + 6px); min-width: 18px; height: 18px; padding: 0 5px; border-radius: 9px; background: #e11d48; color: #fff;
    font: 800 11px/18px inherit; text-align: center; box-shadow: 0 0 0 2px #fff; }
  body { padding-bottom: calc(68px + env(safe-area-inset-bottom)); }
  .map-float, .wa-float { display: none !important; }
  .toast { bottom: calc(84px + env(safe-area-inset-bottom)) !important; }
}
html[data-theme="dark"] .appnav { background: rgba(17,24,33,.94); border-top-color: #243041; }
html[data-theme="dark"] .appnav__i { color: #9aa7b8; }
html[data-theme="dark"] .appnav__i[aria-current="page"] { color: #fff; }
html[data-theme="dark"] .appnav__badge { box-shadow: 0 0 0 2px #111821; }
/* Dans l'appli installée : pas de barre du haut superflue */
@media (display-mode: standalone) { .topbar { display: none; } }
"""

JS = """
/* Application : service worker (rapidité + hors connexion) */
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
}
"""
