// Génère les icônes de l'application (PWA + Android + Play Store) à partir de l'emblème vectoriel
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const svg = fs.readFileSync(path.join(__dirname, '../assets/emblem.svg'), 'utf8').replace('<svg ', '<svg width="100%" ');
const font = 'file://' + '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';
function html(pad, round) {
  return `<html><head><style>@font-face{font-family:L;src:url(${font})}html,body{margin:0;background:transparent}
  .c{width:512px;height:512px;box-sizing:border-box;padding:${pad}px;background:radial-gradient(120% 90% at 30% 15%,#173a66,#0b2545 55%,#071a33);
  border-radius:${round}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${pad > 60 ? 6 : 10}px}
  .t{font:700 ${pad > 60 ? 92 : 118}px/1 L;color:#f7c714;letter-spacing:.06em}.e{width:${pad > 60 ? 74 : 86}%}</style></head>
  <body><div class="c"><div class="t">DATA</div><div class="e">${svg}</div></div></body></html>`;
}
(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 512, height: 512}});
  for (const [name, pad, round] of [['icon-any', 46, 0], ['icon-maskable', 96, 0], ['icon-fg', 112, 0]]) {
    await p.setContent(name === 'icon-fg' ? html(pad, round).replace(/background:radial-gradient\([^;]*\);/, 'background:transparent;') : html(pad, round)); await p.waitForTimeout(300);
    await p.screenshot({path: path.join(out, name + '-512.png'), omitBackground: true});
  }
  // bannière Play Store 1024×500
  const p2 = await b.newPage({viewport: {width: 1024, height: 500}});
  await p2.setContent(`<html><head><style>@font-face{font-family:L;src:url(${font})}body{margin:0}
  .c{width:1024px;height:500px;background:radial-gradient(90% 120% at 15% 10%,#1d4b80,#0b2545 55%,#061528);display:flex;align-items:center;gap:56px;padding:0 70px;box-sizing:border-box;font-family:Poppins,sans-serif;color:#fff}
  .ic{width:250px;flex:0 0 250px;display:flex;flex-direction:column;align-items:center;gap:8px}.t{font:700 64px/1 L;color:#f7c714;letter-spacing:.06em}
  h1{margin:0;font-size:58px;line-height:1.05}h1 b{color:#f7c714}p{margin:14px 0 0;font-size:25px;color:#dbe4f0}
  .ar{font-family:'Noto Sans Arabic',sans-serif;direction:rtl;display:inline-block;margin-top:10px;font-size:28px;color:#f7c714}</style></head>
  <body><div class="c"><div class="ic"><div class="t">DATA</div>${svg.replace('width="100%"','width="250"')}</div>
  <div><h1>Data <b>Librairie</b><br>digitale</h1><p>Papeterie · Livres · Services digitaux<br>Commandez en quelques clics</p><div class="ar">المكتبة الرقمية — اطلب بسهولة</div></div></div></body></html>`);
  await p2.waitForTimeout(400); await p2.screenshot({path: path.join(out, 'play-feature-1024x500.png')});
  await b.close();
})();
