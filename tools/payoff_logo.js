// Het NVHP-logo (origineel bestand, niet nagetekend) in kant-en-klare formaten. Draaien: node tools/payoff_logo.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const R = path.resolve(__dirname, '..') + '/', UIT = R + 'assets/payoff/';
const LOGO = 'data:image/png;base64,' + fs.readFileSync(R + 'assets/img/nvhp-logo-hr.png').toString('base64');
const NAVY = '#14397A', ROOD = '#AC0234';
const basis = extra => `<style>*{margin:0;box-sizing:border-box}html,body{width:100%;height:100%}body{display:flex;align-items:center;justify-content:center;overflow:hidden;background:#fff;position:relative}.r{position:absolute;left:0;right:0;bottom:0;background:${ROOD}}.b{position:absolute;left:0;right:0;bottom:0;background:${NAVY}}${extra}</style>`;
const img = w => `<img src="${LOGO}" style="width:${w}px;height:auto" alt="">`;
const ITEMS = [
  ['logo-vierkant', 1080, 1080, basis('') + `<body>${img(860)}`],
  ['logo-story', 1080, 1920, basis('.r{height:36px}.b{height:150px;bottom:36px}') + `<body>${img(900)}<div class="b"></div><div class="r"></div>`],
  ['logo-linkedin-omslag', 1584, 396, basis('body{justify-content:flex-end;padding-right:90px;background:linear-gradient(100deg,#e3ebf5,#fff 55%)}.r{height:14px}') + `<body>${img(440)}<div class="r"></div>`],
  ['logo-e-mailbanner', 1200, 240, basis('body{justify-content:flex-start;padding-left:40px;border-top:8px solid ' + ROOD + '}') + `<body>${img(300)}`],
  ['logo-vergaderachtergrond', 1920, 1080, basis('body{align-items:flex-start;justify-content:flex-end;padding:50px 60px;background:linear-gradient(135deg,#fff,#e6edf6)}.r{height:18px}') + `<body>${img(420)}<div class="r"></div>`],
  ['logo-telefoonachtergrond', 1170, 2532, basis('.r{height:44px}.b{height:260px;bottom:44px}') + `<body>${img(960)}<div class="b"></div><div class="r"></div>`],
  ['logo-poster-a4', 2480, 3508, basis('.r{height:120px}') + `<body>${img(1980)}<div class="r"></div>`],
  ['logo-sticker-rond', 1000, 1000, basis('body{background:none}.c{width:940px;height:940px;border-radius:50%;background:#fff;border:22px solid ' + NAVY + ';display:flex;align-items:center;justify-content:center}') + `<body><div class="c">${img(700)}</div>`, true],
];
(async () => {
  const b = await chromium.launch();
  for (const [naam, w, h, html, transparant] of ITEMS) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent('<!DOCTYPE html><html><head><meta charset="utf-8">' + html + '</body></html>', { waitUntil: 'load' });
    await p.screenshot({ path: UIT + naam + '.png', omitBackground: !!transparant });
    await p.close(); console.log(naam, w + 'x' + h);
  }
  await b.close();
})();
