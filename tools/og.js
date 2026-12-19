// info.hypothecairplanner.nl – deelafbeeldingen (Open Graph, 1200×630) per pagina.
// Invoer: tools/og.json (geschreven door tools/bouw.py): [{naam, kicker, titel, sub, covers?}]
// Uitvoer: assets/img/og/<naam>.jpg. Alleen opnieuw als de invoer wijzigt (tools/.og-hashes.json).
// Gebruik: node tools/og.js  (wordt aangeroepen door python3 tools/bouw.py)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const R = path.resolve(__dirname, '..');
const lijst = JSON.parse(fs.readFileSync(path.join(R, 'tools/og.json'), 'utf8'));
const HF = path.join(R, 'tools/.og-hashes.json');
const oud = fs.existsSync(HF) ? JSON.parse(fs.readFileSync(HF, 'utf8')) : {};
const b64 = (f) => 'data:image/' + (f.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(path.join(R, f)).toString('base64');
const esc = (s) => String(s || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function html(it) {
  const covers = (it.covers || []).map((c, i) => `<img class="cv c${i}" src="${b64(c)}">`).join('');
  const lang = (it.titel || '').length > 70 ? 'lang' : (it.titel || '').length > 44 ? 'mid' : '';
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@500;700&family=Ruda:wght@400;700&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;background:#234765;color:#fff;font-family:Ruda,sans-serif;position:relative;overflow:hidden}
.logo{position:absolute;left:72px;top:54px;width:210px}
.txt{position:absolute;left:72px;top:250px;right:${covers ? '520px' : '90px'}}
.k{display:inline-block;background:#80c7a4;color:#234765;font:700 20px/1 Ruda;letter-spacing:2px;text-transform:uppercase;padding:10px 14px 8px;border-radius:3px;margin-bottom:22px}
h1{margin:0;font:500 60px/1.08 'League Spartan';text-transform:uppercase}h1.mid{font-size:50px}h1.lang{font-size:40px}
.s{margin-top:18px;font:400 24px/1.4 Ruda;color:#cfdde6}
.f{position:absolute;left:72px;bottom:40px;font:400 21px Ruda;color:#9fb6c9}
.band{position:absolute;left:0;right:0;bottom:0;height:14px;background:#80c7a4}
.cv{position:absolute;width:210px;border-radius:3px;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.c0{right:250px;top:96px;transform:rotate(-6deg)}.c1{right:70px;top:70px;transform:rotate(5deg)}.c2{right:160px;top:250px;transform:rotate(-1deg);width:230px}
</style></head><body><img class="logo" src="${b64('assets/img/nvhp-logo-wit.png')}">${covers}
<div class="txt"><div class="k">${esc(it.kicker)}</div><h1 class="${lang}">${esc(it.titel)}</h1>${it.sub ? `<div class="s">${esc(it.sub)}</div>` : ''}</div>
<div class="f">info.hypothecairplanner.nl · Voor een hypotheek die klopt</div><div class="band"></div></body></html>`;
}

(async () => {
  const nieuw = {}; const todo = [];
  for (const it of lijst) {
    const h = crypto.createHash('md5').update(JSON.stringify(it)).update(html.toString()).digest('hex');
    nieuw[it.naam] = h;
    if (oud[it.naam] !== h || !fs.existsSync(path.join(R, 'assets/img/og', it.naam + '.jpg'))) todo.push(it);
  }
  if (todo.length) {
    const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
    for (const it of todo) {
      await p.setContent(html(it), { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(R, 'assets/img/og', it.naam + '.jpg'), type: 'jpeg', quality: 84 });
    }
    await b.close();
  }
  fs.writeFileSync(HF, JSON.stringify(nieuw, null, 1) + '\n');
  console.log(`og-afbeeldingen: ${todo.length} gemaakt, ${lijst.length} totaal`);
})();
