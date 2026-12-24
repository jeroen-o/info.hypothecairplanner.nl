// Maakt de pay-off "Voor een hypotheek die kl♥pt" in verschillende formaten (assets/payoff/). Draaien: node tools/payoff.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const UIT = path.resolve(__dirname, '..', 'assets/payoff') + '/';
const NAVY = '#14397A', ROOD = '#AC0234';
const hart = (kleur, extra = '') => `<svg class="h" ${extra} viewBox="0 0 32 29" aria-hidden="true"><path fill="${kleur}" d="M16 29C9 23 0 16.6 0 8.6 0 3.6 3.7 0 8.3 0c3 0 5.9 1.7 7.7 4.6C17.800 1.700 20.700 0 23.700 0 28.300 0 32 3.600 32 8.600 32 16.600 23 23 16 29z"/></svg>`;
const tekst = (kleur, hk, regels) => regels === 1
  ? `<p class="t" style="color:${kleur}">Voor een hypotheek die kl${hart(hk)}pt</p>`
  : `<p class="t" style="color:${kleur}">Voor<br>een hypotheek<br>die kl${hart(hk)}pt</p>`;
const css = (fs_, extra = '') => `<style>*{margin:0;box-sizing:border-box}html,body{width:100%;height:100%}body{display:flex;align-items:center;justify-content:center;font-family:"DejaVu Sans",Verdana,sans-serif;font-weight:700;overflow:hidden}
.t{font-size:${fs_}px;line-height:1.28;text-align:center;letter-spacing:-.005em;white-space:nowrap}.h{display:inline-block;width:.82em;height:.74em;vertical-align:-.03em;margin:0 .02em}${extra}</style>`;
const ITEMS = [
  ['payoff-vierkant-wit', 1080, 1080, css(118) + `<body style="background:#fff">${tekst(NAVY, ROOD, 3)}`],
  ['payoff-vierkant-blauw', 1080, 1080, css(118) + `<body style="background:${NAVY}">${tekst('#fff', '#FF4D6D', 3)}`],
  ['payoff-story', 1080, 1920, css(124, '.g{position:absolute;width:1500px;height:1360px;left:-210px;top:280px;opacity:.09}.t{position:relative}') + `<body style="background:${NAVY}">${hart('#fff', 'class="g"').replace('class="h" ', '')}${tekst('#fff', '#FF4D6D', 3)}`],
  ['payoff-linkedin-omslag', 1584, 396, css(74, 'body{justify-content:flex-end;padding-right:110px}') + `<body style="background:linear-gradient(100deg,#0f2c61,${NAVY} 60%,#1d4a96)">${tekst('#fff', '#FF4D6D', 1)}`],
  ['payoff-e-mailbanner', 1200, 240, css(58, 'body{border-top:8px solid ' + ROOD + '}') + `<body style="background:#fff">${tekst(NAVY, ROOD, 1)}`],
  ['payoff-sticker-rond', 1000, 1000, css(84, '.c{width:940px;height:940px;border-radius:50%;background:#fff;border:26px solid ' + ROOD + ';display:flex;align-items:center;justify-content:center}') + `<body><div class="c">${tekst(NAVY, ROOD, 3)}</div>`, true],
  ['payoff-transparant-blauw', 3000, 520, css(176) + `<body>${tekst(NAVY, ROOD, 1)}`, true],
  ['payoff-transparant-wit', 3000, 520, css(176) + `<body>${tekst('#fff', '#FF4D6D', 1)}`, true],
  ['payoff-telefoonachtergrond', 1170, 2532, css(120, '.g{position:absolute;width:1700px;height:1540px;left:-265px;top:500px;opacity:.08}.t{position:relative}') + `<body style="background:linear-gradient(180deg,#0f2c61,${NAVY})">${hart('#fff', 'class="g"').replace('class="h" ', '')}${tekst('#fff', '#FF4D6D', 3)}`],
  ['payoff-vergaderachtergrond', 1920, 1080, css(52, 'body{align-items:flex-end;justify-content:flex-end;padding:0 70px 60px}') + `<body style="background:linear-gradient(135deg,#f4f7fb,#dfe8f4)">${tekst(NAVY, ROOD, 1)}`],
  ['payoff-poster-a4', 2480, 3508, css(270, '.r{position:absolute;left:0;right:0;bottom:0;height:120px;background:' + ROOD + '}') + `<body style="background:#fff">${tekst(NAVY, ROOD, 3)}<div class="r"></div>`],
];
(async () => {
  const b = await chromium.launch();
  for (const [naam, w, h, html, transparant] of ITEMS) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent('<!DOCTYPE html><html><head><meta charset="utf-8">' + html + '</body></html>');
    await p.screenshot({ path: UIT + naam + '.png', omitBackground: !!transparant });
    await p.close(); console.log(naam, w + 'x' + h);
  }
  // kloppend hart: losse beelden voor de gif (samenvoegen gebeurt in tools/payoff_gif.py)
  const p = await b.newPage({ viewport: { width: 600, height: 600 } }); fs.mkdirSync(UIT + 'tmp', { recursive: true });
  const schalen = [1, 1.18, 1.04, 1.24, 1, 1, 1, 1];
  for (let i = 0; i < schalen.length; i++) {
    await p.setContent('<!DOCTYPE html><html><head><meta charset="utf-8">' + css(66, `.h{transform:scale(${schalen[i]});transform-origin:50% 60%}`) + `<body style="background:#fff">${tekst(NAVY, ROOD, 3)}</body></html>`);
    await p.screenshot({ path: UIT + 'tmp/f' + i + '.png' });
  }
  await b.close();
})();
