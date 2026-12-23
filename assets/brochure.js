/* info.hypothecairplanner.nl – persoonlijke NVHP-brochure (alles in de browser, met pdf-lib).
   Profiel wordt gedeeld met Consumenten Marketing (localStorage 'finrecht-marketing-v1'). */
(function () {
  'use strict';
  var SLEUTEL = 'finrecht-marketing-v1';
  var D = JSON.parse(document.getElementById('br-data').textContent);
  var $ = function (id) { return document.getElementById(id); };
  var VELDEN = ['n', 'k', 't', 'e', 'w', 'a', 'lu', 'kvk', 'afm'];
  function kvkAfm() { var s = function (v) { return (v || '').replace(/^\s*(kvk|afm)[\s:.-]*/i, '').trim(); }; return [P.kvk && s(P.kvk) ? 'KvK ' + s(P.kvk) : '', P.afm && s(P.afm) ? 'AFM ' + s(P.afm) : ''].filter(Boolean).join(' · '); }
  var P = lees();

  function lees() {
    var o = {};
    try { o = JSON.parse(localStorage.getItem(SLEUTEL) || '{}') || {}; } catch (e) { o = {}; }
    if (typeof o !== 'object') o = {};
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
      status('Bewaard op dit apparaat.');
    } catch (e) { status('Bewaren lukt niet in deze browser (privévenster of opslag vol).'); }
  }
  var bT; function bewaarLater() { clearTimeout(bT); bT = setTimeout(bewaar, 500); }
  function status(m) { $('br-status').textContent = m; }
  var tT; function toast(m, ms) { var t = $('br-toast'); t.textContent = m; t.classList.add('aan'); clearTimeout(tT); tT = setTimeout(function () { t.classList.remove('aan'); }, ms || 5000); }

  /* ---- formulier ---- */
  function naarForm() {
    VELDEN.forEach(function (k) { $('br-' + k).value = P[k]; });
    $('br-r').checked = P.r; toonLogo(); toonFoto();
  }
  VELDEN.forEach(function (k) {
    $('br-' + k).addEventListener('input', function () { P[k] = this.value.trim(); if (k === 'lu') { logoUrlPng = null; toonLogo(); } bewaarLater(); });
  });
  $('br-r').addEventListener('change', function () { P.r = this.checked; bewaarLater(); });
  function toonLogo() {
    var v = $('br-logo-vak');
    if (P.logo) v.innerHTML = '<img alt="Je logo" src="' + P.logo + '">';
    else if (/^https?:\/\//i.test(P.lu)) v.innerHTML = '<img alt="Je logo (URL)" src="' + P.lu.replace(/"/g, '%22') + '" onerror="this.parentNode.textContent=\'Logo-URL niet gevonden\'">';
    else v.textContent = 'Geen logo';
  }
  function toonFoto() { var v = $('br-foto-vak'); if (P.foto) v.innerHTML = '<img alt="Je foto" src="' + P.foto + '">'; else v.textContent = 'Geen foto'; }

  function leesBeeld(file, cb) {
    var u = URL.createObjectURL(file), img = new Image();
    img.onload = function () { cb(img); URL.revokeObjectURL(u); };
    img.onerror = function () { URL.revokeObjectURL(u); toast('Dit bestand kan niet worden gelezen. Gebruik PNG of JPG.'); };
    img.src = u;
  }
  $('br-logo').addEventListener('change', function () {
    var f = this.files[0]; if (!f) return;
    leesBeeld(f, function (img) {
      var s = Math.min(1, 800 / img.width, 400 / img.height), c = document.createElement('canvas');
      c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      P.logo = c.toDataURL('image/png'); toonLogo(); bewaarLater();
    });
    this.value = '';
  });
  $('br-logo-weg').addEventListener('click', function () { P.logo = ''; P.lu = ''; $('br-lu').value = ''; toonLogo(); bewaarLater(); });
  $('br-foto').addEventListener('change', function () {
    var f = this.files[0]; if (!f) return;
    leesBeeld(f, function (img) {
      var z = Math.min(img.width, img.height), c = document.createElement('canvas'); c.width = c.height = 600;
      c.getContext('2d').drawImage(img, (img.width - z) / 2, (img.height - z) * 0.3, z, z, 0, 0, 600, 600);
      P.foto = c.toDataURL('image/jpeg', 0.86); toonFoto(); bewaarLater();
    });
    this.value = '';
  });
  $('br-foto-weg').addEventListener('click', function () { P.foto = ''; toonFoto(); bewaarLater(); });
  $('br-wis').addEventListener('click', function () {
    if (!confirm('Alle bewaarde gegevens op dit apparaat wissen (ook voor Consumenten Marketing)?')) return;
    try { localStorage.removeItem(SLEUTEL); } catch (e) {}
    P = lees(); naarForm(); status('Gegevens gewist.');
  });

  $('br-pb-down').addEventListener('click', function () { bewaar(); var r = NVHPProfiel.download(); toast(r === 'leeg' ? 'Vul eerst je gegevens in.' : 'Bestand gedownload. Bewaar het op een veilige plek.'); });
  $('br-pb-up').addEventListener('change', function () {
    var f = this.files && this.files[0]; this.value = '';
    NVHPProfiel.upload(f, function (fout) { if (fout) { toast(fout); return; } P = lees(); naarForm(); status('Gegevens geladen uit het bestand.'); toast('Je gegevens zijn geladen en bewaard op dit apparaat.'); });
  });

  /* ---- hulpjes voor beelden ---- */
  function bytesUitDataUrl(u) { var b = atob(u.split(',')[1]), a = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; }
  function canvasPng(c) { return new Promise(function (ok) { c.toBlob(function (b) { b.arrayBuffer().then(function (x) { ok(new Uint8Array(x)); }); }, 'image/png'); }); }
  function laad(src, cors) {
    return new Promise(function (ok, nee) { var i = new Image(); if (cors) i.crossOrigin = 'anonymous'; i.onload = function () { ok(i); }; i.onerror = nee; i.src = src; });
  }
  var logoUrlPng = null;
  function logoBytes() {
    if (P.logo) return Promise.resolve(bytesUitDataUrl(P.logo));
    if (!/^https?:\/\//i.test(P.lu)) return Promise.resolve(null);
    if (logoUrlPng) return Promise.resolve(logoUrlPng);
    return laad(P.lu, true).then(function (img) {
      var s = Math.min(1, 800 / img.width, 400 / img.height), c = document.createElement('canvas');
      c.width = Math.max(1, Math.round(img.width * s)); c.height = Math.max(1, Math.round(img.height * s));
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      return canvasPng(c); // gooit een fout als de website het logo niet vrijgeeft (CORS)
    }).then(function (b) { logoUrlPng = b; return b; }, function () {
      toast('Het logo op dit webadres kon niet worden geladen: de website staat dat niet toe. Upload je logo als bestand; de brochure wordt nu zonder logo gemaakt.', 9000);
      return null;
    });
  }
  function fotoRond() {
    if (!P.foto) return Promise.resolve(null);
    return laad(P.foto).then(function (img) {
      var c = document.createElement('canvas'); c.width = c.height = 480; var x = c.getContext('2d');
      x.beginPath(); x.arc(240, 240, 240, 0, Math.PI * 2); x.closePath(); x.clip();
      x.drawImage(img, 0, 0, 480, 480); return canvasPng(c);
    });
  }
  var nvhpLogo = null;
  function nvhpBytes() { return nvhpLogo ? Promise.resolve(nvhpLogo) : fetch('assets/img/nvhp-logo.png').then(function (r) { return r.arrayBuffer(); }).then(function (b) { nvhpLogo = new Uint8Array(b); return nvhpLogo; }); }

  /* ---- PDF ---- */
  var L = window.PDFLib;
  var NAVY = L.rgb(22 / 255, 50 / 255, 107 / 255), ROOD = L.rgb(176 / 255, 0, 56 / 255), TXT = L.rgb(0.2, 0.22, 0.26),
      GRIJS = L.rgb(0.45, 0.48, 0.52), BEIGE = L.rgb(0.957, 0.949, 0.929), WIT = L.rgb(1, 1, 1), LICHT = L.rgb(0.76, 0.82, 0.9);

  function veilig(f, s) { var o = ''; String(s || '').replace(/[\r\n\t]+/g, ' ').split('').forEach(function (ch) { try { f.encodeText(ch); o += ch; } catch (e) {} }); return o.replace(/\s+/g, ' ').trim(); }
  function past(f, s, size, max) { s = veilig(f, s); if (f.widthOfTextAtSize(s, size) <= max) return s; while (s.length > 1 && f.widthOfTextAtSize(s + '…', size) > max) s = s.slice(0, -1); return s.replace(/\s+$/, '') + '…'; }
  function regels(f, s, size, max) {
    var w = veilig(f, s).split(' '), r = [], cur = '';
    w.forEach(function (x) { var t = cur ? cur + ' ' + x : x; if (f.widthOfTextAtSize(t, size) > max && cur) { r.push(cur); cur = x; } else cur = t; });
    if (cur) r.push(cur); return r;
  }
  function rondeRect(page, x, y, w, h, r, kleur) {
    var p = 'M' + r + ',0 H' + (w - r) + ' Q' + w + ',0 ' + w + ',' + r + ' V' + (h - r) + ' Q' + w + ',' + h + ' ' + (w - r) + ',' + h +
            ' H' + r + ' Q0,' + h + ' 0,' + (h - r) + ' V' + r + ' Q0,0 ' + r + ',0 Z';
    page.drawSvgPath(p, { x: x, y: y + h, color: kleur }); // svg-y loopt omlaag vanaf (x, y+h)
  }
  function rol() { return P.r ? 'Erkend Hypothecair Planner' : 'Hypotheekadviseur'; }
  function website() { return (P.w || '').replace(/^https?:\/\/(www\.)?/i, 'www.').replace(/^www\.www\./, 'www.').replace(/\/$/, ''); }
  function adresEenRegel() { return (P.a || '').split(/\n+/).map(function (s) { return s.trim(); }).filter(Boolean).join(', '); }

  function tekenLogo(page, img, x1, yTop, maxW, maxH) {
    var s = Math.min(maxW / img.width, maxH / img.height), w = img.width * s, h = img.height * s;
    page.drawImage(img, { x: x1 - w, y: yTop - (maxH + h) / 2, width: w, height: h });
  }

  function voorkant(page, F, logo, foto, d) {
    var W = page.getWidth(), H = page.getHeight(), sx = W / 595.28, sy = H / 841.89;
    if (logo) tekenLogo(page, logo, 555 * sx, H - 38 * sy, 165 * sx, 78 * sy);
    // contactkaart onder de foto, boven de voettekst
    var h = 64 * sy, vb = (d.vb || 63) * sy, fo = (d.fo || 149) * sy, x = 40 * sx, w = 515 * sx, y = vb + Math.max(6, Math.min(30 * sy, (fo - vb - h) / 2));
    rondeRect(page, x, y, w, h, 6, BEIGE);
    page.drawRectangle({ x: x, y: y + 8, width: 3, height: h - 16, color: ROOD });
    var tx = x + 18;
    if (foto) { var d = h - 14; page.drawImage(foto, { x: x + 14, y: y + 7, width: d, height: d }); tx = x + 14 + d + 14; }
    var max = x + w - 14 - tx;
    page.drawText(veilig(F.b, (P.r ? 'Jouw Erkend Hypothecair Planner' : 'Jouw hypotheekadviseur').toUpperCase()), { x: tx, y: y + h - 13, size: 6.6, font: F.b, color: ROOD });
    page.drawText(past(F.tb, P.n || P.k || '', 14, max), { x: tx, y: y + h - 27, size: 13, font: F.tb, color: NAVY });
    var l2 = [P.n ? rol() : '', P.n ? P.k : ''].filter(Boolean).join(' · ');
    if (l2) page.drawText(past(F.r, l2, 8.2, max), { x: tx, y: y + h - 38, size: 8.2, font: F.r, color: TXT });
    var l3 = [P.t, P.e, website()].filter(Boolean).join('  ·  ');
    if (l3) page.drawText(past(F.b, l3, 8.2, max), { x: tx, y: y + h - 49, size: 8.2, font: F.b, color: NAVY });
    var l4 = [adresEenRegel(), kvkAfm()].filter(Boolean).join('  ·  ');
    if (l4) page.drawText(past(F.r, l4, 7.6, max), { x: tx, y: y + h - 59, size: 7.6, font: F.r, color: GRIJS });
  }

  function contactpagina(pdf, F, logo, foto, nvhp, titel) {
    var page = pdf.addPage([595.28, 841.89]), W = 595.28, H = 841.89, x0 = 56, max = W - 2 * x0;
    var nl = nvhp.scale(130 / nvhp.width); page.drawImage(nvhp, { x: x0 - 6, y: H - 44 - nl.height, width: nl.width, height: nl.height });
    if (logo) tekenLogo(page, logo, W - x0, H - 40, 170, 80);
    var y = H - 230;
    page.drawText(veilig(F.b, (P.r ? 'Jouw Erkend Hypothecair Planner' : 'Jouw hypotheekadviseur').toUpperCase()), { x: x0, y: y, size: 8, font: F.b, color: ROOD });
    y -= 40; page.drawText('Vragen over deze', { x: x0, y: y, size: 32, font: F.tb, color: NAVY });
    y -= 36; page.drawText('brochure?', { x: x0, y: y, size: 32, font: F.tb, color: NAVY });
    y -= 32;
    var tekst = 'In deze brochure (' + titel + ') lees je de hoofdlijnen. Wat het voor jouw situatie betekent, bespreek ik graag persoonlijk met je. Neem gerust contact met me op.';
    regels(F.r, tekst, 11.5, max).forEach(function (r) { page.drawText(r, { x: x0, y: y, size: 11.5, font: F.r, color: TXT }); y -= 18; });
    // blauwe kaart
    var rijen = [['TELEFOON', P.t], ['E-MAIL', P.e], ['WEBSITE', website()], ['ADRES', adresEenRegel()], ['KVK EN AFM', kvkAfm()]].filter(function (r) { return r[1]; });
    var kh = Math.max(250, 110 + 36 * rijen.length), ky = y - 26 - kh;
    rondeRect(page, x0, ky, max, kh, 8, NAVY);
    var tx = x0 + 28, top = ky + kh - 32;
    if (foto) { page.drawCircle({ x: x0 + 28 + 64, y: ky + kh - 28 - 64, size: 66, color: WIT }); page.drawImage(foto, { x: x0 + 28, y: ky + kh - 28 - 128, width: 128, height: 128 }); tx = x0 + 28 + 128 + 28; }
    var mx = x0 + max - 24 - tx;
    page.drawText(past(F.tb, P.n || P.k || '', 22, mx), { x: tx, y: top - 10, size: 22, font: F.tb, color: WIT });
    var sub = [P.n ? rol() : '', P.n ? P.k : ''].filter(Boolean).join(' · ');
    if (sub) page.drawText(past(F.r, sub, 11, mx), { x: tx, y: top - 30, size: 11, font: F.r, color: LICHT });
    var yy = top - 62;
    rijen.forEach(function (r) {
      if (!r[1]) return;
      page.drawText(r[0], { x: tx, y: yy, size: 7.5, font: F.b, color: LICHT });
      page.drawText(past(F.r, r[1], 11.5, mx), { x: tx, y: yy - 14, size: 11.5, font: F.r, color: WIT });
      yy -= 36;
    });
    // over de EHP (tekst naar 'Over de NVHP' in de brochures)
    var oy = ky - 44;
    if (P.r) {
      page.drawLine({ start: { x: x0, y: oy + 18 }, end: { x: x0 + max, y: oy + 18 }, thickness: 1, color: ROOD });
      page.drawText('Over de Erkend Hypothecair Planner', { x: x0, y: oy - 6, size: 15, font: F.tb, color: NAVY }); oy -= 26;
      regels(F.r, 'Circa 1.150 Erkend Hypothecair Planners zijn verenigd in de Nederlandse Vereniging van Hypothecair Planners (NVHP). Jaarlijks investeren zij veel tijd en geld in aanvullende opleidingen en zij zijn onderworpen aan een strenge gedragscode. Het Klachteninstituut Financiële Dienstverlening betrekt deze gedragscode in haar oordeelsvorming wanneer een klacht over een lid van de NVHP wordt voorgelegd.', 10, max)
        .forEach(function (r) { page.drawText(r, { x: x0, y: oy, size: 10, font: F.r, color: TXT }); oy -= 15.5; });
    }
    // voet
    page.drawText('Voor een hypotheek die klopt', { x: x0, y: 38, size: 14, font: F.ti, color: NAVY });
    var nt = past(F.r, 'Toegevoegd door ' + (P.k || P.n || 'je adviseur') + ' · brochure: uitgave van de NVHP', 7.5, 280);
    page.drawText(nt, { x: W - x0 - F.r.widthOfTextAtSize(nt, 7.5), y: 41, size: 7.5, font: F.r, color: GRIJS });
  }

  function bestandsnaam(d) {
    var w = (P.n || P.k || 'persoonlijk').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    return 'nvhp-' + d.s + '-' + w + '.pdf';
  }
  function download(bytes, naam) {
    var b = new Blob([bytes], { type: 'application/pdf' }), a = document.createElement('a');
    a.href = URL.createObjectURL(b); a.download = naam; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000);
  }

  function maak(i) {
    var d = D[i];
    return Promise.all([fetch('brochures/' + d.s + '.pdf').then(function (r) { if (!r.ok) throw new Error('pdf'); return r.arrayBuffer(); }), logoBytes(), fotoRond(), nvhpBytes()])
      .then(function (r) {
        return L.PDFDocument.load(r[0]).then(function (pdf) {
          return Promise.all([
            pdf.embedFont(L.StandardFonts.Helvetica), pdf.embedFont(L.StandardFonts.HelveticaBold),
            pdf.embedFont(L.StandardFonts.TimesRomanBold), pdf.embedFont(L.StandardFonts.TimesRomanBoldItalic),
            r[1] ? pdf.embedPng(r[1]) : null, r[2] ? pdf.embedPng(r[2]) : null, pdf.embedPng(r[3])
          ]).then(function (x) {
            var F = { r: x[0], b: x[1], tb: x[2], ti: x[3] };
            if ($('br-voor').checked) voorkant(pdf.getPage(0), F, x[4], x[5], d);
            if ($('br-achter').checked) contactpagina(pdf, F, x[4], x[5], x[6], d.t);
            pdf.setTitle(d.t + (P.k || P.n ? ' – ' + (P.k || P.n) : ''));
            pdf.setAuthor(P.n || P.k || 'NVHP'); pdf.setCreator('info.hypothecairplanner.nl');
            return pdf.save();
          });
        });
      }).then(function (bytes) { download(bytes, bestandsnaam(d)); return bytes.length; });
  }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('.br-maak'); if (!b) return;
    if (!P.n && !P.k) { toast('Vul eerst je naam of kantoor in bij Jouw gegevens.'); $('br-n').focus(); return; }
    var oud = b.textContent; b.disabled = true; b.textContent = 'Bezig…';
    maak(+b.dataset.i).then(function (n) { toast('Je persoonlijke brochure is gedownload (' + (n / 1e6).toFixed(1).replace('.', ',') + ' MB).'); },
      function (e) { console.error(e); toast('Het maken van de brochure lukte niet. Probeer het opnieuw of gebruik het origineel.'); })
      .then(function () { b.disabled = false; b.textContent = oud; });
  });

  naarForm();
  window.BR_maak = maak; // voor testen

  /* ---------- insluitcode voor de eigen website ---------- */
  function webUrl() {
    var basis = location.href.replace(/[#?].*$/, '').replace(/[^\/]*$/, '') + 'brochure-embed.html', d = ['b=' + encodeURIComponent($('br-web-b').value)];
    ['n', 'k', 't', 'e', 'w', 'a', 'kvk', 'afm'].forEach(function (k) { if (P[k]) d.push(k + '=' + encodeURIComponent(P[k])); });
    if (/^https:\/\//.test(P.lu || '')) d.push('lu=' + encodeURIComponent(P.lu));
    if (P.r) d.push('r=1');
    return basis + '?' + d.join('&');
  }
  function webCode() {
    var u = webUrl(), tt = $('br-web-b').options[$('br-web-b').selectedIndex].text;
    $('br-web-voorbeeld').href = u;
    $('br-web-code').value = '<iframe src="' + u.replace(/&/g, '&amp;').replace(/"/g, '&quot;') + '" title="' + tt.replace(/"/g, '&quot;') + '" style="width:100%;max-width:920px;height:' + $('br-web-h2').value + 'px;border:0" loading="lazy" allowfullscreen></iframe>';
  }
  function webKopie(tekst, ok) {
    var klaar = function () { var s = $('br-toast'); if (s) { s.textContent = ok; s.classList.add('toon'); setTimeout(function () { s.classList.remove('toon'); }, 3500); } };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(tekst).then(klaar, function () {}); else { $('br-web-code').select(); try { document.execCommand('copy'); klaar(); } catch (e) {} }
  }
  if ($('br-web-b')) {
    ['br-web-b', 'br-web-h2'].forEach(function (id) { $(id).addEventListener('change', webCode); });
    document.addEventListener('input', function () { setTimeout(webCode, 50); });
    document.addEventListener('change', function () { setTimeout(webCode, 50); });
    $('br-web-kopie').addEventListener('click', function () { webCode(); webKopie($('br-web-code').value, 'Insluitcode gekopieerd. Plak hem in een HTML-blok op je website.'); });
    $('br-web-link').addEventListener('click', function () { webKopie(webUrl(), 'Link gekopieerd.'); });
    webCode();
  }
})();
