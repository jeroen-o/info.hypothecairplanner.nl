/* info.hypothecairplanner.nl – Marketingstudio. Alles wordt in de browser gemaakt (canvas, pdf-lib, qrcode-generator).
   Profiel gedeeld met Consumenten marketing en Brochures (localStorage 'finrecht-marketing-v1'). */
(function () {
  'use strict';
  var SLEUTEL = 'finrecht-marketing-v1';
  var D = JSON.parse(document.getElementById('st-data').textContent);
  var $ = function (id) { return document.getElementById(id); };
  var VELDEN = ['n', 'k', 't', 'e', 'w', 'a', 'lu', 'kvk', 'afm'];
  function kvkAfm() { var s = function (v) { return (v || '').replace(/^\s*(kvk|afm)[\s:.-]*/i, '').trim(); }; return [P.kvk && s(P.kvk) ? 'KvK ' + s(P.kvk) : '', P.afm && s(P.afm) ? 'AFM ' + s(P.afm) : ''].filter(Boolean).join(' · '); }
  var NAVY = '#234765', MINT = '#80c7a4', LICHT = '#eef3f6', GRIJS = '#5b6b78';
  var KOP = '"League Spartan", Arial, sans-serif', BODY = 'Ruda, Arial, sans-serif';
  var P = lees();

  /* ---------- profiel ---------- */
  function lees() {
    var o = {};
    try { o = JSON.parse(localStorage.getItem(SLEUTEL) || '{}') || {}; } catch (e) { o = {}; }
    if (typeof o !== 'object' || !o) o = {};
    VELDEN.forEach(function (k) { if (typeof o[k] !== 'string') o[k] = ''; });
    if (typeof o.logo !== 'string') o.logo = '';
    if (typeof o.foto !== 'string') o.foto = '';
    o.r = !!o.r;
    return o;
  }
  function bewaar() {
    try {
      var o = {}; try { o = JSON.parse(localStorage.getItem(SLEUTEL) || '{}') || {}; } catch (e) {}
      VELDEN.concat(['r', 'logo', 'foto']).forEach(function (k) { o[k] = P[k]; });
      if (o.mee === undefined) o.mee = true;
      localStorage.setItem(SLEUTEL, JSON.stringify(o));
      $('st-status').textContent = 'Bewaard op dit apparaat.';
    } catch (e) { $('st-status').textContent = 'Bewaren lukt niet in deze browser (privévenster of opslag vol).'; }
  }
  var bT; function bewaarLater() { clearTimeout(bT); bT = setTimeout(bewaar, 500); }
  var tT; function toast(m, ms) { var t = $('st-toast'); t.textContent = m; t.classList.add('aan'); clearTimeout(tT); tT = setTimeout(function () { t.classList.remove('aan'); }, ms || 5000); }

  function naarForm() {
    VELDEN.forEach(function (k) { $('st-' + k).value = P[k]; });
    $('st-r').checked = P.r; toonBeeld('logo'); toonBeeld('foto');
  }
  VELDEN.forEach(function (k) {
    $('st-' + k).addEventListener('input', function () { P[k] = this.value.trim(); bewaarLater(); allesLater(); });
  });
  $('st-r').addEventListener('change', function () { P.r = this.checked; bewaarLater(); allesLater(); });
  function toonBeeld(w) {
    var v = $('st-' + w + '-vak');
    if (P[w]) v.innerHTML = '<img alt="Je ' + w + '" src="' + P[w] + '">'; else v.textContent = w === 'logo' ? 'Geen logo' : 'Geen foto';
  }
  function leesBestand(file, max, type, cb) {
    var u = URL.createObjectURL(file), img = new Image();
    img.onload = function () {
      var s = Math.min(1, max[0] / img.width, max[1] / img.height), c = document.createElement('canvas');
      c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
      var x = c.getContext('2d');
      if (type === 'image/jpeg') { x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); }
      x.drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(u); cb(c.toDataURL(type, 0.88));
    };
    img.onerror = function () { URL.revokeObjectURL(u); toast('Dit bestand kan niet worden gelezen. Gebruik PNG of JPG.'); };
    img.src = u;
  }
  $('st-logo').addEventListener('change', function () {
    var f = this.files[0]; if (!f) return;
    leesBestand(f, [800, 400], 'image/png', function (d) { P.logo = d; beeld.logo = null; toonBeeld('logo'); bewaar(); alles(); });
  });
  $('st-foto').addEventListener('change', function () {
    var f = this.files[0]; if (!f) return;
    var u = URL.createObjectURL(f), img = new Image();
    img.onload = function () { // vierkant uitsnijden
      var z = Math.min(img.width, img.height), c = document.createElement('canvas'); c.width = c.height = Math.min(500, z);
      c.getContext('2d').drawImage(img, (img.width - z) / 2, (img.height - z) / 2, z, z, 0, 0, c.width, c.height);
      URL.revokeObjectURL(u); P.foto = c.toDataURL('image/jpeg', 0.88); beeld.foto = null; toonBeeld('foto'); bewaar(); alles();
    };
    img.onerror = function () { URL.revokeObjectURL(u); toast('Dit bestand kan niet worden gelezen. Gebruik PNG of JPG.'); };
    img.src = u;
  });
  $('st-logo-weg').addEventListener('click', function () { P.logo = ''; beeld.logo = null; $('st-logo').value = ''; toonBeeld('logo'); bewaar(); alles(); });
  $('st-foto-weg').addEventListener('click', function () { P.foto = ''; beeld.foto = null; $('st-foto').value = ''; toonBeeld('foto'); bewaar(); alles(); });

  /* ---------- hulpfuncties ---------- */
  var cache = {};
  function laad(src) {
    if (!src) return Promise.resolve(null);
    if (!cache[src]) cache[src] = new Promise(function (ok) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { ok(null); }; i.src = src; });
    return cache[src];
  }
  var beeld = {};
  function beelden() {
    var it = item();
    return Promise.all([laad(P.logo), laad(P.foto), laad('assets/img/hp/' + fotoNaam() + '.jpg'), laad('assets/img/nvhp-logo.png'), laad('assets/img/nvhp-logo-wit.png?v=2'), fonts()])
      .then(function (r) { beeld = { logo: r[0], foto: r[1], thema: r[2], nvhp: r[3], nvhpWit: r[4] }; return it; });
  }
  var fontP;
  function fonts() {
    if (!fontP) fontP = document.fonts ? Promise.all(['700 40px "League Spartan"', '500 40px "League Spartan"', '400 40px Ruda', '700 40px Ruda'].map(function (f) { return document.fonts.load(f); })).catch(function () {}) : Promise.resolve();
    return fontP;
  }
  function item() { return D.items[+$('st-item').value || 0]; }
  function fotoNaam() { return $('st-fotokeuze').value || item().foto; }
  function deelUrl(it) {
    var q = [];
    [['n', P.n], ['k', P.k], ['t', P.t], ['e', P.e], ['w', /^https?:\/\//i.test(P.w) ? P.w : '']].forEach(function (p) { if (p[1]) q.push(p[0] + '=' + encodeURIComponent(p[1])); });
    return it.u + (q.length ? '?' + q.join('&') : '');
  }
  function eigenUrl(pagina) {
    var q = [];
    [['n', P.n], ['k', P.k], ['t', P.t], ['e', P.e], ['w', /^https?:\/\//i.test(P.w) ? P.w : ''], ['lu', /^https?:\/\//i.test(P.lu) ? P.lu : ''], ['r', P.r ? '1' : '']].forEach(function (p) { if (p[1]) q.push(p[0] + '=' + encodeURIComponent(p[1])); });
    return D.site + pagina + (q.length ? '?' + q.join('&') : '');
  }
  function kaal(u) { return (u || '').replace(/^https?:\/\/(www\.)?/i, '').replace(/\/$/, ''); }
  function naamOf() { return P.n || 'Jouw naam'; }
  function bestand(s) { return (s + (P.n ? '-' + P.n : '')).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }

  function regels(x, tekst, max) {
    var uit = [];
    String(tekst).split('\n').forEach(function (alinea) {
      var w = alinea.split(' '), r = '';
      w.forEach(function (woord) {
        var p = r ? r + ' ' + woord : woord;
        if (x.measureText(p).width > max && r) { uit.push(r); r = woord; } else r = p;
      });
      uit.push(r);
    });
    return uit;
  }
  function tekst(x, t, px, py, max, lh, maxR) {
    var r = regels(x, t, max);
    if (maxR && r.length > maxR) { r = r.slice(0, maxR); r[maxR - 1] = r[maxR - 1].replace(/\s*\S*$/, '') + '…'; }
    r.forEach(function (l, i) { x.fillText(l, px, py + i * lh); });
    return py + r.length * lh;
  }
  function passend(x, t, max, maxR, groot, klein, gewicht, fam) { // grootste lettergrootte waarbij de tekst in maxR regels past
    for (var s = groot; s > klein; s -= 2) { x.font = gewicht + ' ' + s + 'px ' + fam; if (regels(x, t, max).length <= maxR) return s; }
    x.font = gewicht + ' ' + klein + 'px ' + fam; return klein;
  }
  function vul(x, img, px, py, w, h) { // object-fit: cover
    if (!img) { x.fillStyle = LICHT; x.fillRect(px, py, w, h); return; }
    var s = Math.max(w / img.width, h / img.height), sw = w / s, sh = h / s;
    x.drawImage(img, (img.width - sw) / 2, (img.height - sh) / 2, sw, sh, px, py, w, h);
  }
  function past(x, img, px, py, w, h, links) { // object-fit: contain
    if (!img) return 0;
    var s = Math.min(w / img.width, h / img.height), iw = img.width * s, ih = img.height * s;
    x.drawImage(img, links ? px : px + (w - iw) / 2, py + (h - ih) / 2, iw, ih); return iw;
  }
  function rond(x, px, py, w, h, r) { x.beginPath(); x.moveTo(px + r, py); x.arcTo(px + w, py, px + w, py + h, r); x.arcTo(px + w, py + h, px, py + h, r); x.arcTo(px, py + h, px, py, r); x.arcTo(px, py, px + w, py, r); x.closePath(); }
  function cirkelFoto(x, img, cx, cy, r, rand) {
    if (!img) return false;
    x.save(); x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); x.clip(); vul(x, img, cx - r, cy - r, r * 2, r * 2); x.restore();
    if (rand) { x.lineWidth = rand; x.strokeStyle = '#fff'; x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); x.stroke(); }
    return true;
  }
  function qr(x, url, px, py, size) {
    var q = qrcode(0, 'M'); q.addData(url); q.make();
    var n = q.getModuleCount(), m = size / (n + 4);
    x.fillStyle = '#fff'; x.fillRect(px, py, size, size); x.fillStyle = '#000';
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (q.isDark(r, c)) x.fillRect(Math.floor(px + (c + 2) * m), Math.floor(py + (r + 2) * m), Math.ceil(m), Math.ceil(m));
  }
  function contactRegels() {
    var r = [];
    if (P.t) r.push('T  ' + P.t);
    if (P.e) r.push('E  ' + P.e);
    if (P.w) r.push('W  ' + kaal(P.w));
    return r;
  }
  function contactBlok(x, px, py, w, kleur, schaal) { // foto + naam + kantoor + contact; geeft hoogte terug
    var s = schaal || 1, fr = 70 * s, tx = px;
    if (cirkelFoto(x, beeld.foto, px + fr, py + fr, fr, 4 * s)) tx = px + fr * 2 + 28 * s;
    var y = py + 34 * s;
    x.fillStyle = kleur; x.textBaseline = 'alphabetic';
    x.font = '700 ' + Math.round(38 * s) + 'px ' + KOP; x.fillText(naamOf(), tx, y);
    x.font = '400 ' + Math.round(27 * s) + 'px ' + BODY;
    if (P.k) { y += 38 * s; x.fillText(P.k, tx, y); }
    if (P.r) { y += 34 * s; x.fillText('Erkend Hypothecair Planner', tx, y); }
    contactRegels().forEach(function (l) { y += 36 * s; x.fillText(l, tx, y); });
    return Math.max(y - py + 14 * s, fr * 2);
  }
  function logoPil(x, px, py, maxW, h) { // eigen logo op witte pil, anders niets
    if (!beeld.logo) return;
    var s = Math.min((maxW - 40) / beeld.logo.width, (h - 24) / beeld.logo.height), w = beeld.logo.width * s + 40;
    x.fillStyle = '#fff'; rond(x, px, py, w, h, 14); x.fill();
    x.drawImage(beeld.logo, px + 20, py + (h - beeld.logo.height * s) / 2, beeld.logo.width * s, beeld.logo.height * s);
  }
  function blobVan(c, type, q) { return new Promise(function (ok) { c.toBlob(ok, type, q); }); }
  function download(blob, naam) {
    var u = URL.createObjectURL(blob), a = document.createElement('a'); a.href = u; a.download = naam;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
  }
  function pdfVan(canvassen, b, h) {
    return PDFLib.PDFDocument.create().then(function (doc) {
      doc.setTitle(item().t); doc.setAuthor(P.n || 'NVHP'); doc.setProducer('info.hypothecairplanner.nl');
      return canvassen.reduce(function (p, c) {
        return p.then(function () { return blobVan(c, 'image/jpeg', 0.9); }).then(function (bl) { return bl.arrayBuffer(); })
          .then(function (buf) { return doc.embedJpg(buf); }).then(function (img) { doc.addPage([b, h]).drawImage(img, { x: 0, y: 0, width: b, height: h }); });
      }, Promise.resolve()).then(function () { return doc.save(); });
    }).then(function (bytes) { return new Blob([bytes], { type: 'application/pdf' }); });
  }
  function kopieer(tekst, html) {
    if (html && window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) {
      return navigator.clipboard.write([new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([tekst], { type: 'text/plain' }) })]).then(function () { return true; }, function () { return kopieer(tekst); });
    }
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(tekst).then(function () { return true; }, function () { return oud(tekst); });
    return Promise.resolve(oud(tekst));
    function oud(t) { var a = document.createElement('textarea'); a.value = t; a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} a.remove(); return ok; }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function nieuw(w, h) { var c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

  /* ---------- 1. carrousel 1080 × 1350 ---------- */
  function carrousel(it) {
    var W = 1080, H = 1350, dia = [];
    // dia 1: foto + hook
    var c = nieuw(W, H), x = c.getContext('2d');
    vul(x, beeld.thema, 0, 0, W, 760);
    x.fillStyle = NAVY; x.fillRect(0, 740, W, H - 740);
    x.fillStyle = MINT; x.fillRect(80, 820, 90, 8);
    x.font = '700 30px ' + BODY; x.fillStyle = MINT; x.fillText((it.kicker || 'Hypotheek').toUpperCase(), 80, 880);
    x.fillStyle = '#fff'; var s = passend(x, it.hook, W - 160, 5, 64, 40, '700', KOP); tekst(x, it.hook, 80, 960, W - 160, s * 1.15, 5);
    x.font = '400 28px ' + BODY; x.fillStyle = '#c9d6e3'; x.fillText('Swipe voor 4 tips  →', 80, H - 70);
    x.textAlign = 'right'; x.fillText('1/6', W - 80, H - 70); x.textAlign = 'left';
    logoPil(x, 60, 50, 420, 120);
    dia.push(c);
    // dia 2-5: punten
    it.punten.forEach(function (p, i) {
      var c = nieuw(W, H), x = c.getContext('2d');
      x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
      x.fillStyle = LICHT; x.fillRect(0, 0, W, 300);
      x.fillStyle = MINT; x.font = '700 220px ' + KOP; x.fillText('0' + (i + 1), 70, 280);
      x.fillStyle = NAVY; x.font = '500 30px ' + BODY; x.fillText(it.t.length > 52 ? it.t.slice(0, 50) + '…' : it.t, 80, 380);
      x.fillStyle = MINT; x.fillRect(80, 410, 90, 8);
      x.fillStyle = NAVY; var s = passend(x, p, W - 160, 7, 78, 44, '700', KOP), n = Math.min(regels(x, p, W - 160).length, 7), lh = s * 1.2; tekst(x, p, 80, Math.max(520, 450 + (H - 130 - 450 - n * lh) / 2 + s * 0.85), W - 160, lh, 7);
      x.fillStyle = NAVY; x.fillRect(0, H - 130, W, 130);
      x.fillStyle = '#fff'; x.font = '700 28px ' + BODY; x.fillText(naamOf() + (P.k ? '  ·  ' + P.k : ''), 80, H - 55);
      x.textAlign = 'right'; x.font = '400 28px ' + BODY; x.fillText((i + 2) + '/6', W - 80, H - 55); x.textAlign = 'left';
      dia.push(c);
    });
    // dia 6: afsluiter + contact
    c = nieuw(W, H); x = c.getContext('2d');
    x.fillStyle = NAVY; x.fillRect(0, 0, W, H);
    x.fillStyle = MINT; x.fillRect(80, 150, 90, 8);
    x.fillStyle = '#fff'; s = passend(x, it.cta, W - 160, 4, 70, 44, '700', KOP); var y = tekst(x, it.cta, 80, 250, W - 160, s * 1.15, 4);
    x.font = '400 32px ' + BODY; x.fillStyle = '#c9d6e3'; tekst(x, 'Neem gerust contact op. We denken graag met je mee.', 80, y + 40, W - 160, 44, 2);
    x.fillStyle = 'rgba(255,255,255,.08)'; rond(x, 60, 720, W - 120, 420, 18); x.fill();
    contactBlok(x, 100, 780, W - 200, '#fff', 1.15);
    if (beeld.logo) logoPil(x, 80, H - 170, 460, 110);
    x.font = '400 26px ' + BODY; x.fillStyle = '#c9d6e3'; x.textAlign = 'right'; x.fillText('6/6', W - 80, H - 70); x.textAlign = 'left';
    dia.push(c);
    return dia;
  }

  /* ---------- 2. story 1080 × 1920 ---------- */
  function story(it, c) {
    var W = 1080, H = 1920, x = c.getContext('2d');
    vul(x, beeld.thema, 0, 0, W, 900);
    x.fillStyle = NAVY; x.fillRect(0, 860, W, H - 860);
    logoPil(x, 60, 70, 460, 130);
    x.fillStyle = MINT; x.font = '700 34px ' + BODY; x.fillText((it.kicker || 'Hypotheek').toUpperCase(), 80, 960);
    x.fillStyle = '#fff'; var s = passend(x, it.hook, W - 160, 5, 72, 44, '700', KOP); var y = tekst(x, it.hook, 80, 1050, W - 160, s * 1.15, 5);
    x.font = '400 36px ' + BODY; x.fillStyle = '#dbe5ee';
    y = tekst(x, it.punten[0], 80, y + 40, W - 160, 50, 4);
    x.fillStyle = 'rgba(255,255,255,.08)'; rond(x, 60, H - 470, W - 120, 400, 18); x.fill();
    contactBlok(x, 100, H - 420, W - 200, '#fff', 1.1);
    return c;
  }

  /* ---------- 3. flyer A5 (1240 × 1748) ---------- */
  function flyer(it, c) {
    var W = 1240, H = 1748, x = c.getContext('2d');
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    vul(x, beeld.thema, 0, 0, W, 520);
    logoPil(x, 50, 40, 480, 130);
    var y = 600;
    x.fillStyle = MINT; x.fillRect(80, y - 30, 90, 8);
    x.fillStyle = GRIJS; x.font = '700 28px ' + BODY; x.fillText((it.kicker || 'Hypotheek').toUpperCase(), 80, y + 20);
    x.fillStyle = NAVY; var s = passend(x, it.t, W - 160, 3, 66, 44, '700', KOP); y = tekst(x, it.t, 80, y + 95, W - 160, s * 1.12, 3);
    x.font = '400 32px ' + BODY; x.fillStyle = '#33414d'; y = tekst(x, it.kort, 80, y + 20, W - 160, 46, 4);
    y += 20;
    it.punten.forEach(function (p) {
      x.fillStyle = MINT; x.beginPath(); x.arc(98, y + 14, 16, 0, Math.PI * 2); x.fill();
      x.strokeStyle = '#fff'; x.lineWidth = 5; x.beginPath(); x.moveTo(89, y + 14); x.lineTo(96, y + 22); x.lineTo(108, y + 6); x.stroke();
      x.fillStyle = '#33414d'; x.font = '400 29px ' + BODY; y = tekst(x, p, 135, y + 24, W - 215 - 300, 40, 3) + 16;
    });
    // QR rechts naast de punten
    var qy = Math.max(y - 330, 1000);
    qr(x, deelUrl(it), W - 360, qy, 280);
    x.fillStyle = NAVY; x.font = '700 24px ' + BODY; x.textAlign = 'center'; x.fillText('Scan voor meer informatie', W - 220, qy + 320); x.textAlign = 'left';
    // contactbalk
    x.fillStyle = NAVY; x.fillRect(0, H - 320, W, 320);
    contactBlok(x, 80, H - 280, W - 160, '#fff', 1);
    if (!beeld.foto && !beeld.logo) past(x, beeld.nvhpWit, W - 330, H - 260, 250, 160);
    return c;
  }

  /* ---------- 4. e-mailbanner 1200 × 300 ---------- */
  function mailBanner(it, c) {
    var W = 1200, H = 300, x = c.getContext('2d');
    x.fillStyle = NAVY; x.fillRect(0, 0, W, H);
    vul(x, beeld.thema, 0, 0, 380, H);
    x.fillStyle = MINT; x.fillRect(380, 0, 10, H);
    x.fillStyle = MINT; x.font = '700 24px ' + BODY; x.fillText((it.kicker || 'Hypotheek').toUpperCase(), 430, 70);
    x.fillStyle = '#fff'; var s = passend(x, it.t, beeld.logo ? 500 : 720, 2, 46, 30, '700', KOP); tekst(x, it.t, 430, 125, beeld.logo ? 500 : 720, s * 1.12, 2);
    x.fillStyle = MINT; x.font = '700 28px ' + BODY; x.fillText('Lees meer  ›', 430, 260);
    if (beeld.logo) { x.fillStyle = '#fff'; rond(x, W - 250, 50, 210, 200, 14); x.fill(); past(x, beeld.logo, W - 235, 65, 180, 170); }
    return c;
  }
  function mailHtml(it, c) {
    return '<a href="' + esc(deelUrl(it)) + '" target="_blank"><img src="' + c.toDataURL('image/png') + '" width="600" height="150" alt="' + esc(it.t) + '" style="display:block;border:0;width:600px;max-width:100%;height:auto"></a>';
  }

  /* ---------- 5. nieuwsbriefblok ---------- */
  function nbHtml(it) {
    var img = D.site + 'assets/img/marketing/og-' + it.s + '.jpg';
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;border-collapse:collapse;font-family:Arial,Helvetica,sans-serif">' +
      '<tr><td><a href="' + esc(deelUrl(it)) + '" target="_blank"><img src="' + img + '" width="600" alt="' + esc(it.t) + '" style="display:block;width:100%;max-width:600px;height:auto;border:0"></a></td></tr>' +
      '<tr><td style="padding:18px 0 6px;font-size:22px;line-height:1.25;font-weight:bold;color:' + NAVY + '">' + esc(it.t) + '</td></tr>' +
      '<tr><td style="padding:0 0 10px;font-size:15px;line-height:1.55;color:#33414d">' + esc(it.kort) + '</td></tr>' +
      '<tr><td style="padding:0 0 14px;font-size:15px;line-height:1.55;color:#33414d"><ul style="margin:0;padding-left:20px">' + it.punten.slice(0, 3).map(function (p) { return '<li style="margin:0 0 6px">' + esc(p) + '</li>'; }).join('') + '</ul></td></tr>' +
      '<tr><td style="padding:0 0 22px"><a href="' + esc(deelUrl(it)) + '" target="_blank" style="display:inline-block;background:' + NAVY + ';color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 22px;border-radius:4px">Lees meer</a></td></tr></table>';
  }
  function nbTekst(it) { return it.t + '\n\n' + it.kort + '\n\n' + it.punten.slice(0, 3).map(function (p) { return '- ' + p; }).join('\n') + '\n\nLees meer: ' + deelUrl(it); }

  /* ---------- 6. videoscript ---------- */
  function videoscript(it) {
    var v = [
      'VIDEOSCRIPT: ' + it.t.toUpperCase(), 'Duur: 30 tot 60 seconden. Film staand (9:16) voor Instagram en WhatsApp, of liggend voor LinkedIn en je website.', '',
      '[0–5 sec] OPENING (direct in beeld, geen intro)', it.hook, '',
      '[5–40 sec] VIER PUNTEN (elk punt een eigen shot of tekst in beeld)'];
    it.punten.forEach(function (p, i) { v.push((i + 1) + '. ' + p); });
    v.push('', '[40–50 sec] AFSLUITING', it.cta, '',
      '[50–60 sec] WIE BEN JE', 'Ik ben ' + naamOf() + (P.k ? ' van ' + P.k : '') + (P.r ? ', Erkend Hypothecair Planner' : '') + '. ' + (P.t ? 'Bel me op ' + P.t : 'Neem gerust contact met me op') + (P.w ? ' of kijk op ' + kaal(P.w) : '') + '.', '',
      'TEKST BIJ HET BERICHT', it.kort, 'Meer weten? ' + deelUrl(it), '',
      'TIPS', '- Ondertitel je video: de meeste mensen kijken zonder geluid.', '- Kijk in de camera en praat zoals je met een klant praat.', '- Noem geen rentes of bedragen die snel veranderen.');
    return v.join('\n');
  }

  /* ---------- 7. reviewkaartje A6 (1240 × 1748) ---------- */
  function review(c) {
    var W = 1240, H = 1748, x = c.getContext('2d'), u = $('st-rev-u').value.trim();
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    x.fillStyle = NAVY; x.fillRect(0, 0, W, 520);
    if (beeld.logo) logoPil(x, 80, 70, 520, 150); else past(x, beeld.nvhpWit, 80, 60, 300, 180, true);
    x.fillStyle = '#fff'; x.font = '700 82px ' + KOP; x.fillText('Bedankt voor', 80, 360); x.fillText('je vertrouwen!', 80, 450);
    x.fillStyle = '#33414d'; x.font = '400 40px ' + BODY;
    var y = tekst(x, 'Ben je tevreden over ons advies? We horen graag hoe je het hebt ervaren. Een review helpt anderen bij het kiezen van een adviseur.', 80, 620, W - 160, 56, 5);
    var q = 520, qx = (W - q) / 2; y += 30;
    if (/^https?:\/\//i.test(u)) qr(x, u, qx, y, q);
    else { x.strokeStyle = '#b9c2ca'; x.setLineDash([12, 10]); x.lineWidth = 4; x.strokeRect(qx, y, q, q); x.setLineDash([]); x.fillStyle = GRIJS; x.font = '400 32px ' + BODY; x.textAlign = 'center'; x.fillText('Vul hierboven de link', W / 2, y + q / 2 - 10); x.fillText('naar je reviewpagina in', W / 2, y + q / 2 + 34); x.textAlign = 'left'; }
    x.fillStyle = NAVY; x.font = '700 38px ' + BODY; x.textAlign = 'center'; x.fillText('Scan de code en laat een review achter', W / 2, y + q + 70); x.textAlign = 'left';
    x.fillStyle = LICHT; x.fillRect(0, H - 220, W, 220);
    x.fillStyle = NAVY; x.font = '700 40px ' + KOP; x.fillText(naamOf(), 80, H - 130);
    x.font = '400 30px ' + BODY; x.fillText([P.k, P.t].filter(Boolean).join('  ·  '), 80, H - 80);
    return c;
  }

  /* ---------- 8. brief A4 (1240 × 1754) ---------- */
  function briefpapier(x, W, H) {
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    var lw = past(x, beeld.logo, 100, 80, 420, 150, true);
    if (!lw) { x.fillStyle = NAVY; x.font = '700 44px ' + KOP; x.fillText(P.k || naamOf(), 100, 170); }
    x.textAlign = 'right'; x.fillStyle = GRIJS; x.font = '400 24px ' + BODY;
    var r = [P.k || P.n].concat((P.a || '').split('\n')).concat([P.t, P.e, kaal(P.w), kvkAfm()]).filter(Boolean), y = 100;
    r.forEach(function (l) { x.fillText(l, W - 100, y); y += 34; }); x.textAlign = 'left';
    x.fillStyle = MINT; x.fillRect(100, 290, W - 200, 4);
    x.fillStyle = NAVY; x.fillRect(0, H - 40, W, 40);
  }
  function datum() { return new Date().toLocaleDateString('nl-NL', { day: 'numeric', month: 'long', year: 'numeric' }); }
  function briefTekst() {
    var b = D.brieven[+$('st-brief-k').value || 0], k = $('st-brief-n').value.trim();
    return { b: b, aanhef: 'Beste ' + (k || '[naam klant]') + ',', slot: ['Met vriendelijke groet,', '', naamOf()].concat(P.k ? [P.k] : []).concat(P.r ? ['Erkend Hypothecair Planner'] : []) };
  }
  function brief(c) {
    var W = 1240, H = 1754, x = c.getContext('2d'), d = briefTekst();
    briefpapier(x, W, H);
    x.fillStyle = '#222'; x.font = '400 28px ' + BODY; x.fillText(((P.a || '').split('\n').pop().replace(/^\d{4}\s?[A-Z]{2}\s*/, '') || '') + (P.a ? ', ' : '') + datum(), 100, 380);
    x.font = '700 30px ' + BODY; x.fillStyle = NAVY; x.fillText('Onderwerp: ' + d.b.onderwerp, 100, 450);
    x.fillStyle = '#222'; x.font = '400 29px ' + BODY;
    var y = 540; x.fillText(d.aanhef, 100, y); y += 64;
    d.b.tekst.forEach(function (p) { y = tekst(x, p, 100, y, W - 200, 44) + 24; });
    y += 20; d.slot.forEach(function (l, i) { x.font = (i === 2 ? '700 ' : '400 ') + '29px ' + BODY; x.fillText(l, 100, y); y += 42; });
    return c;
  }
  function briefPlat() {
    var d = briefTekst();
    return [d.b.onderwerp, '', d.aanhef, ''].concat(d.b.tekst.map(function (p) { return p + '\n'; })).concat(d.slot).concat([P.t, P.e].filter(Boolean)).join('\n');
  }

  /* ---------- 9. checklist A4 ---------- */
  function checklist(c) {
    var W = 1240, H = 1754, x = c.getContext('2d'), cl = D.checklists[+$('st-check-k').value || 0];
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    x.fillStyle = NAVY; x.fillRect(0, 0, W, 330);
    if (beeld.logo) logoPil(x, 90, 50, 440, 110);
    x.fillStyle = '#fff'; var s = passend(x, cl.t, W - 180, 2, 58, 40, '700', KOP); tekst(x, cl.t, 90, beeld.logo ? 230 : 140, W - 180, s * 1.12, 2);
    x.fillStyle = '#33414d'; x.font = '400 30px ' + BODY; var y = tekst(x, cl.intro, 90, 400, W - 180, 42, 3) + 20;
    var kol = (W - 180 - 50) / 2, ys = [y, y];
    cl.blokken.forEach(function (b, i) {
      var k = i % 2, px = 90 + k * (kol + 50), py = ys[k];
      x.fillStyle = MINT; x.fillRect(px, py, 70, 6);
      x.fillStyle = NAVY; x.font = '700 34px ' + KOP; x.fillText(b[0], px, py + 52); py += 90;
      x.font = '400 27px ' + BODY;
      b[1].forEach(function (r) {
        x.strokeStyle = NAVY; x.lineWidth = 3; x.strokeRect(px, py - 24, 30, 30);
        x.fillStyle = '#33414d'; py = tekst(x, r, px + 50, py, kol - 50, 38, 4) + 18;
      });
      ys[k] = py + 30;
    });
    x.fillStyle = LICHT; x.fillRect(0, H - 270, W, 270);
    contactBlok(x, 90, H - 235, W - 180, NAVY, 0.95);
    return c;
  }

  /* ---------- 10. agenda (.ics) ---------- */
  function ics() {
    var r = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//NVHP//Marketingstudio//NL', 'CALSCALE:GREGORIAN'], nu = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
    D.planner.forEach(function (p) {
      var d = new Date(2027, p.m - 1, 1); while (d.getDay() !== 1) d.setDate(d.getDate() + 1);
      var dag = '2027' + ('0' + p.m).slice(-2) + ('0' + d.getDate()).slice(-2);
      var it = D.items.filter(function (x) { return x.s === p.s; })[0] || { t: p.s };
      var omschr = (p.r + '. Maak je materiaal in de Marketingstudio: ' + D.site + 'marketingstudio.html').replace(/[,;]/g, function (c) { return '\\' + c; });
      r.push('BEGIN:VEVENT', 'UID:nvhp-studio-2027-' + p.m + '@info.hypothecairplanner.nl', 'DTSTAMP:' + nu, 'DTSTART;VALUE=DATE:' + dag,
        'SUMMARY:' + ('Marketing: ' + it.t).replace(/[,;]/g, function (c) { return '\\' + c; }), 'DESCRIPTION:' + omschr, 'TRANSP:TRANSPARENT', 'END:VEVENT');
    });
    r.push('END:VCALENDAR');
    return r.join('\r\n');
  }

  /* ---------- tekenen ---------- */
  var dias = [];
  function alles() {
    return beelden().then(function (it) {
      dias = carrousel(it);
      var vb = $('st-car-vb'); vb.innerHTML = '';
      dias.forEach(function (c, i) { c.className = 'st-c-car'; c.setAttribute('role', 'img'); c.setAttribute('aria-label', 'Dia ' + (i + 1)); vb.appendChild(c); });
      story(it, $('st-story-c')); flyer(it, $('st-flyer-c')); mailBanner(it, $('st-mail-c'));
      $('st-nb-vb').innerHTML = nbHtml(it);
      $('st-video-t').value = videoscript(it);
      review($('st-rev-c')); brief($('st-brief-c')); checklist($('st-check-c'));
      var pu = eigenUrl('adviseur.html'), ru = eigenUrl('rekenhulp.html');
      $('st-pag-u').value = pu; $('st-pag-open').href = pu; $('st-rek-u').value = ru; $('st-rek-open').href = ru;
    });
  }
  var aT; function allesLater() { clearTimeout(aT); aT = setTimeout(alles, 350); }
  ['st-item', 'st-fotokeuze'].forEach(function (id) { $(id).addEventListener('change', alles); });
  ['st-rev-u', 'st-brief-n'].forEach(function (id) { $(id).addEventListener('input', allesLater); });
  ['st-brief-k', 'st-check-k'].forEach(function (id) { $(id).addEventListener('change', alles); });

  function bezig(knop, fn) {
    if (knop.disabled) return; var t = knop.textContent; knop.disabled = true; knop.textContent = 'Bezig…';
    alles().then(fn).catch(function (e) { console.error(e); toast('Er ging iets mis bij het maken. Probeer het opnieuw.'); })
      .then(function () { knop.disabled = false; knop.textContent = t; });
  }
  $('st-car-pdf').addEventListener('click', function () {
    bezig(this, function () { return pdfVan(dias, 1080, 1350).then(function (b) { download(b, 'carrousel-' + bestand(item().s) + '.pdf'); toast('Carrousel gedownload. Upload de PDF bij een LinkedIn-bericht via ‘Document toevoegen’.', 7000); }); });
  });
  $('st-story-png').addEventListener('click', function () {
    bezig(this, function () { return blobVan($('st-story-c'), 'image/png').then(function (b) { download(b, 'story-' + bestand(item().s) + '.png'); }); });
  });
  $('st-story-deel').addEventListener('click', function () {
    bezig(this, function () {
      return blobVan($('st-story-c'), 'image/png').then(function (b) {
        var f = new File([b], 'story-' + bestand(item().s) + '.png', { type: 'image/png' });
        if (navigator.canShare && navigator.canShare({ files: [f] })) return navigator.share({ files: [f], text: item().t + ' ' + deelUrl(item()) }).catch(function () {});
        download(b, f.name); toast('Delen kan hier niet direct; de afbeelding is gedownload.');
      });
    });
  });
  $('st-flyer-pdf').addEventListener('click', function () {
    bezig(this, function () { return pdfVan([$('st-flyer-c')], 419.53, 595.28).then(function (b) { download(b, 'flyer-a5-' + bestand(item().s) + '.pdf'); }); });
  });
  $('st-mail-png').addEventListener('click', function () {
    bezig(this, function () { return blobVan($('st-mail-c'), 'image/png').then(function (b) { download(b, 'e-mailbanner-' + bestand(item().s) + '.png'); toast('Banner gedownload. Voeg hem in je handtekening in en koppel hem aan de link van de klantpagina.', 7000); }); });
  });
  $('st-mail-html').addEventListener('click', function () {
    bezig(this, function () {
      var it = item();
      return kopieer(deelUrl(it), mailHtml(it, $('st-mail-c'))).then(function (ok) { toast(ok ? 'Banner met link gekopieerd. Plak hem in de handtekening-editor van Outlook. In Gmail: upload de PNG en voeg de link toe.' : 'Kopiëren lukt niet in deze browser.', 8000); });
    });
  });
  $('st-nb-kopie').addEventListener('click', function () {
    var it = item(); kopieer(nbTekst(it), nbHtml(it)).then(function (ok) { toast(ok ? 'Nieuwsbriefblok gekopieerd. Plak het in je nieuwsbrief-editor.' : 'Kopiëren lukt niet in deze browser.'); });
  });
  $('st-nb-code').addEventListener('click', function () {
    kopieer(nbHtml(item())).then(function (ok) { toast(ok ? 'HTML-code gekopieerd. Plak hem in een HTML- of codeblok.' : 'Kopiëren lukt niet in deze browser.'); });
  });
  $('st-video-kopie').addEventListener('click', function () { kopieer($('st-video-t').value).then(function (ok) { toast(ok ? 'Script gekopieerd.' : 'Kopiëren lukt niet in deze browser.'); }); });
  $('st-rev-pdf').addEventListener('click', function () {
    if (!/^https?:\/\//i.test($('st-rev-u').value.trim())) { toast('Vul eerst de link naar je reviewpagina in.'); $('st-rev-u').focus(); return; }
    bezig(this, function () { return pdfVan([$('st-rev-c')], 297.64, 419.53).then(function (b) { download(b, 'reviewkaartje-' + bestand('a6') + '.pdf'); }); });
  });
  $('st-rev-png').addEventListener('click', function () {
    if (!/^https?:\/\//i.test($('st-rev-u').value.trim())) { toast('Vul eerst de link naar je reviewpagina in.'); $('st-rev-u').focus(); return; }
    bezig(this, function () { return blobVan($('st-rev-c'), 'image/png').then(function (b) { download(b, 'reviewkaartje-' + bestand('a6') + '.png'); }); });
  });
  $('st-brief-pdf').addEventListener('click', function () {
    bezig(this, function () { return pdfVan([$('st-brief-c')], 595.28, 841.89).then(function (b) { download(b, 'brief-' + bestand(D.brieven[+$('st-brief-k').value].s) + '.pdf'); }); });
  });
  $('st-brief-kopie').addEventListener('click', function () { kopieer(briefPlat()).then(function (ok) { toast(ok ? 'Brieftekst gekopieerd. Plak hem in je eigen briefsjabloon of e-mail.' : 'Kopiëren lukt niet in deze browser.'); }); });
  $('st-check-pdf').addEventListener('click', function () {
    bezig(this, function () { return pdfVan([$('st-check-c')], 595.28, 841.89).then(function (b) { download(b, 'checklist-' + bestand(D.checklists[+$('st-check-k').value].s) + '.pdf'); }); });
  });
  $('st-plan-ics').addEventListener('click', function () { download(new Blob([ics()], { type: 'text/calendar' }), 'marketingplanner-2027.ics'); toast('Agendabestand gedownload. Open het om de 12 momenten in je agenda te zetten.'); });
  Array.prototype.forEach.call(document.querySelectorAll('.st-link'), function (b) {
    b.addEventListener('click', function () {
      var i = D.items.map(function (x) { return x.s; }).indexOf(b.getAttribute('data-s'));
      if (i >= 0) { $('st-item').value = i; $('st-fotokeuze').value = ''; alles(); $('st-carrousel').scrollIntoView({ behavior: 'smooth' }); toast('Onderwerp gekozen: ' + D.items[i].t); }
    });
  });
  $('st-pag-kopie').addEventListener('click', function () { kopieer($('st-pag-u').value).then(function (ok) { toast(ok ? 'Link gekopieerd.' : 'Kopiëren lukt niet.'); }); });
  $('st-rek-kopie').addEventListener('click', function () { kopieer($('st-rek-u').value).then(function (ok) { toast(ok ? 'Link gekopieerd.' : 'Kopiëren lukt niet.'); }); });
  $('st-rek-embed').addEventListener('click', function () {
    var code = '<iframe src="' + esc($('st-rek-u').value) + '" title="Rekenhulp maandlasten hypotheek" style="width:100%;max-width:720px;height:860px;border:0" loading="lazy"></iframe>';
    kopieer(code).then(function (ok) { toast(ok ? 'Insluitcode gekopieerd. Plak hem in een HTML-blok op je website.' : 'Kopiëren lukt niet.'); });
  });

  // onderwerp uit de link (#onderwerp) overnemen
  var h = decodeURIComponent(location.hash.slice(1)), hi = D.items.map(function (x) { return x.s; }).indexOf(h);
  if (hi >= 0) $('st-item').value = hi;
  $('st-pb-down').addEventListener('click', function () { bewaar(); var r = NVHPProfiel.download(); toast(r === 'leeg' ? 'Vul eerst je gegevens in.' : 'Bestand gedownload. Bewaar het op een veilige plek.'); });
  $('st-pb-up').addEventListener('change', function () {
    var f = this.files && this.files[0]; this.value = '';
    NVHPProfiel.upload(f, function (fout) { if (fout) { toast(fout); return; } P = lees(); beeld = {}; naarForm(); alles(); toast('Je gegevens zijn geladen en bewaard op dit apparaat.'); });
  });
  naarForm(); alles();
})();
