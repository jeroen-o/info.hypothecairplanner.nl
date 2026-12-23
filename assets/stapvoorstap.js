/* Stap voor stap: kantoorgegevens in het boekje, afdrukken/PDF via een nieuw venster.
   Profiel gedeeld met brochures en consumentenmarketing (localStorage 'finrecht-marketing-v1'). */
(function () {
  'use strict';
  var SLEUTEL = 'finrecht-marketing-v1', VELDEN = ['n', 'k', 't', 'e', 'w', 'a', 'lu', 'kvk', 'afm'];
  function $(id) { return document.getElementById(id); }
  function lees() { try { var o = JSON.parse(localStorage.getItem(SLEUTEL) || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } }
  function bewaar(o) { try { localStorage.setItem(SLEUTEL, JSON.stringify(o)); } catch (e) { melding('Opslaan in deze browser lukt niet (bijvoorbeeld in een privévenster).'); } }
  var EMBED = document.body.classList.contains('sv-embed'), LINKVELDEN = ['n', 'k', 't', 'e', 'w', 'a', 'kvk', 'afm', 'lu', 'r'];
  function uitLink() {  /* ingesloten: gegevens uit de link, niets opslaan (werkt ook als de browser opslag in iframes blokkeert) */
    var q = new URLSearchParams(location.search), o = {};
    LINKVELDEN.forEach(function (k) { var v = q.get(k); if (v) o[k] = v.slice(0, k === 'a' ? 160 : 300); });
    o.r = o.r === '1';
    return o;
  }
  var BOEK = document.getElementById('sv-boek'), CFG = { embed: BOEK.getAttribute('data-embed') || 'stap-voor-stap-embed.html', titel: BOEK.getAttribute('data-titel') || 'Stap voor stap uitleg over een hypotheek', naam: BOEK.getAttribute('data-naam') || 'nvhp-stap-voor-stap-hypotheek-2027' };
  var P = EMBED ? uitLink() : lees();
  function melding(t) { var s = $('sv-status'); if (s) s.textContent = t; }
  function el(tag, cls, txt) { var x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; }
  function logoSrc() { return EMBED ? (/^https:\/\//.test(P.lu || '') ? P.lu : '') : P.logo || (/^https:\/\//.test(P.lu || '') ? P.lu : ''); }
  function heeft() { return !!(P.n || P.k || P.t || P.e); }

  function kantoorblok(doel) {
    doel.textContent = '';
    if (!heeft()) { if (!EMBED) doel.appendChild(el('p', 'sv-leeg', 'Vul hierboven je gegevens in; dan staat hier je kantoorblok.')); return; }
    doel.appendChild(el('span', 'sv-rol', P.r ? 'Jouw Erkend Hypothecair Planner' : 'Jouw hypotheekadviseur'));
    if (P.n) doel.appendChild(el('strong', '', P.n));
    if (P.k) { doel.appendChild(document.createElement('br')); doel.appendChild(document.createTextNode(P.k)); }
    (P.a || '').split(/\n/).filter(Boolean).forEach(function (r) { doel.appendChild(document.createElement('br')); doel.appendChild(document.createTextNode(r)); });
    [[P.t, P.e].filter(Boolean).join(' · '), (P.w || '').replace(/^https?:\/\//, '').replace(/\/$/, '')].filter(Boolean).forEach(function (r) { doel.appendChild(document.createElement('br')); doel.appendChild(document.createTextNode(r)); });
    var s = function (v) { return (v || '').replace(/^\s*(kvk|afm)[\s:.-]*/i, '').trim(); }, ka = [s(P.kvk) ? 'KvK ' + s(P.kvk) : '', s(P.afm) ? 'AFM ' + s(P.afm) : ''].filter(Boolean).join(' · ');
    if (ka) doel.appendChild(el('span', 'sv-kvk', ka));
  }
  function toon() {
    document.querySelectorAll('[data-kantoor]').forEach(kantoorblok);
    var src = logoSrc();
    document.querySelectorAll('[data-logo]').forEach(function (d) {
      d.textContent = '';
      if (!src) return;
      var i = new Image(); i.alt = 'Logo ' + (P.k || P.n || 'kantoor'); i.src = src;
      i.onerror = function () { i.remove(); };  // terugval: geen leeg vlak, alleen het NVHP-logo
      d.appendChild(i);
    });
    if (!EMBED) { melding(heeft() ? 'Ingevuld voor ' + (P.k || P.n) : 'Nog geen gegevens ingevuld'); insluit(); }
  }
  function linkUrl() {
    var basis = location.href.replace(/[#?].*$/, '').replace(/[^\/]*$/, '') + CFG.embed, d = [];
    LINKVELDEN.forEach(function (k) {
      if (k === 'r') { if (P.r) d.push('r=1'); return; }
      if (k === 'lu' && !/^https:\/\//.test(P.lu || '')) return;
      if (P[k]) d.push(k + '=' + encodeURIComponent(P[k]));
    });
    return basis + (d.length ? '?' + d.join('&') : '');
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function insluit() {
    if (!$('sv-iframe')) return;
    var u = linkUrl();
    $('sv-link').value = u; $('sv-voorbeeld').href = u;
    $('sv-iframe').value = '<iframe src="' + esc(u) + '" title="' + esc(CFG.titel) + (P.k ? ' – ' + esc(P.k) : '') +
      '" style="width:100%;max-width:960px;height:' + $('sv-iframe-h').value + 'px;border:0" loading="lazy"></iframe>';
  }
  function kopieer(tekst, ok) {
    var klaar = function () { melding(ok); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(tekst).then(klaar, function () { oud(); });
    else oud();
    function oud() { var x = document.createElement('textarea'); x.value = tekst; document.body.appendChild(x); x.select(); try { document.execCommand('copy'); klaar(); } catch (e) { melding('Kopiëren lukt niet; selecteer de tekst en kopieer hem zelf.'); } x.remove(); }
  }
  function vulForm() {
    VELDEN.forEach(function (k) { var f = $('sv-' + k); if (f) f.value = P[k] || ''; });
    $('sv-r').checked = !!P.r;
  }
  if (!EMBED) {
  $('sv-iframe-h').addEventListener('change', insluit);
  $('sv-iframe-kopie').addEventListener('click', function () { kopieer($('sv-iframe').value, 'Insluitcode gekopieerd. Plak hem in een HTML-blok op je website.'); });
  $('sv-link-kopie').addEventListener('click', function () { kopieer($('sv-link').value, 'Link gekopieerd.'); });
  VELDEN.forEach(function (k) {
    var f = $('sv-' + k); if (!f) return;
    f.addEventListener('input', function () { P = lees(); P[k] = f.value.slice(0, k === 'a' ? 160 : 300); bewaar(P); toon(); });
  });
  $('sv-r').addEventListener('change', function () { P = lees(); P.r = $('sv-r').checked; bewaar(P); toon(); });
  $('sv-logo').addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) return;
    if (f.size > 2 * 1024 * 1024) { melding('Dit logo is groter dan 2 MB. Kies een kleiner bestand.'); return; }
    var r = new FileReader();
    r.onload = function () {
      var img = new Image();
      img.onload = function () {
        var svg = /svg/.test(f.type), s = svg ? 1200 / Math.max(img.width || 395, img.height || 150) : Math.min(1, 1200 / Math.max(img.width, img.height)), c = document.createElement('canvas');
        c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        P = lees(); P.logo = c.toDataURL('image/png'); bewaar(P); toon();
      };
      img.src = r.result;
    };
    r.readAsDataURL(f);
  });
  $('sv-logo-weg').addEventListener('click', function () { P = lees(); delete P.logo; P.lu = ''; bewaar(P); vulForm(); toon(); });
  $('sv-pb-down').addEventListener('click', function () { if (window.NVHPProfiel && NVHPProfiel.download() === 'leeg') melding('Er zijn nog geen gegevens om te downloaden.'); });
  $('sv-pb-up').addEventListener('change', function () {
    var inp = this;
    NVHPProfiel.upload(inp.files && inp.files[0], function (fout) { inp.value = ''; if (fout) { melding(fout); return; } P = lees(); vulForm(); toon(); melding('Gegevens geladen voor ' + (P.k || P.n || 'je kantoor')); });
  });
  }

  /* Afdrukken: in een nieuw venster (window.print() werkt niet in een iframe op bijvoorbeeld Google Sites) */
  $('sv-print').addEventListener('click', function () {
    var w = window.open('', '_blank');
    if (!w) { melding('Je browser blokkeert het afdrukvenster. Sta pop-ups toe voor deze site en probeer het opnieuw.'); return; }
    var basis = location.href.replace(/[#?].*$/, '').replace(/[^\/]*$/, '');
    var css = document.querySelector('link[href*="stapvoorstap.css"]').getAttribute('href');
    var fonts = document.querySelector('link[href*="Source+Serif"]').getAttribute('href');
    if (!/^https?:/.test(css)) css = basis + css;
    var boek = $('sv-boek').cloneNode(true);
    boek.querySelectorAll('.sv-terug, .sv-blader, .sv-lees').forEach(function (x) { x.remove(); });
    boek.classList.remove('sv-boekje'); boek.querySelectorAll('.sv-weg').forEach(function (x) { x.classList.remove('sv-weg'); });
    var naam = CFG.naam + (P.k ? '-' + P.k.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') : '');
    w.document.open();
    w.document.write('<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><title>' + naam + '</title><base href="' + basis + '">' +
      '<link rel="stylesheet" href="' + fonts + '"><link rel="stylesheet" href="' + css + '">' +
      (BOEK.classList.contains('hb') ? '<style>@page{@bottom-left{content:"' + CFG.titel.replace(/["\\]/g, '') + '";font:8.5pt "Source Sans 3",Verdana,sans-serif;color:#8a8f9c}@bottom-right{content:counter(page);font:8.5pt "Source Sans 3",Verdana,sans-serif;color:#8a8f9c}}@page:first{@bottom-left{content:""}@bottom-right{content:""}}</style>' : '') + '</head><body class="sv-afdruk">' + boek.outerHTML + '</body></html>');
    w.document.close();
    var klaar = false;
    function pas() {  // elke pagina moet binnen het vel passen: eerst de volle breedte benutten, daarna licht verkleinen
      if (!BOEK.classList.contains('hb')) return;
      var max = 269 * 96 / 25.4;
      w.document.querySelectorAll('.sv-cover, .sv-blad').forEach(function (s) {
        if (s.getBoundingClientRect().height <= max) return;
        s.classList.add('hb-breed');
        var h = s.getBoundingClientRect().height;
        if (h > max) s.style.zoom = Math.max(0.8, max / h).toFixed(3);
      });
    }
    function druk() { if (klaar) return; klaar = true; try { pas(); } catch (e) {} w.focus(); w.print(); }
    w.onload = function () { (w.document.fonts && w.document.fonts.ready ? w.document.fonts.ready : Promise.resolve()).then(function () { setTimeout(druk, 300); }); };
    setTimeout(druk, 4000);
  });


  /* ---------- bladeren als boekje (één blad tegelijk), of doorlopend lezen ---------- */
  var boekEl = $('sv-boek'), bladen = Array.prototype.slice.call(boekEl.querySelectorAll('.sv-cover, .sv-blad, .sv-h')), huidig = 0;
  function naarBoven() {
    if (EMBED) { window.scrollTo(0, 0); return; }
    var r = boekEl.getBoundingClientRect(); if (r.top < 0 || r.top > window.innerHeight * 0.6) window.scrollTo(0, window.pageYOffset + r.top - 70);
  }
  function blader(i, stil) {
    huidig = Math.max(0, Math.min(bladen.length - 1, i));
    if (!boekEl.classList.contains('sv-boekje')) { if (!stil) bladen[huidig].scrollIntoView(); return; }
    bladen.forEach(function (b, n) { b.classList.toggle('sv-weg', n !== huidig); });
    $('sv-teller').textContent = (huidig + 1) + ' / ' + bladen.length;
    $('sv-vorige').disabled = huidig === 0; $('sv-volgende').disabled = huidig === bladen.length - 1;
    if (!stil) naarBoven();
  }
  function modus(boekje) {
    boekEl.classList.toggle('sv-boekje', boekje);
    $('sv-modus').textContent = boekje ? 'Doorlopend lezen' : 'Als boekje lezen';
    if (boekje) blader(huidig, true); else bladen.forEach(function (b) { b.classList.remove('sv-weg'); });
  }
  var spring = $('sv-spring');
  bladen.forEach(function (b, n) {
    var h = b.querySelector('h1, h2'), nr = b.id && /^h\d+$/.test(b.id) ? b.id.slice(1) + '. ' : '';
    var o = document.createElement('option'); o.value = n; o.textContent = nr + (n === 0 ? 'Omslag' : h ? h.textContent : 'Pagina ' + (n + 1)); spring.appendChild(o);
  });
  spring.addEventListener('change', function () { if (spring.value !== '') blader(+spring.value); spring.selectedIndex = 0; });
  $('sv-vorige').addEventListener('click', function () { blader(huidig - 1); });
  $('sv-volgende').addEventListener('click', function () { blader(huidig + 1); });
  $('sv-modus').addEventListener('click', function () { modus(!boekEl.classList.contains('sv-boekje')); });
  function naarAnker(id) { var d = document.getElementById(id), n = d ? bladen.indexOf(d.closest('.sv-cover, .sv-blad, .sv-h')) : -1; if (n >= 0) { blader(n); return true; } return false; }
  boekEl.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="#"]');
    if (a && boekEl.classList.contains('sv-boekje') && naarAnker(a.getAttribute('href').slice(1))) ev.preventDefault();
  });
  document.addEventListener('keydown', function (ev) {
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName) || !boekEl.classList.contains('sv-boekje')) return;
    if (ev.key === 'ArrowRight' || ev.key === 'PageDown') { blader(huidig + 1); ev.preventDefault(); }
    if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { blader(huidig - 1); ev.preventDefault(); }
  });
  var x0 = null, y0 = 0;
  boekEl.addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
  boekEl.addEventListener('touchend', function (ev) {
    if (x0 === null || !boekEl.classList.contains('sv-boekje')) return;
    var dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 70 && Math.abs(dx) > 2 * Math.abs(dy) && !ev.target.closest('.sv-blader, table')) blader(huidig + (dx < 0 ? 1 : -1));
  }, { passive: true });
  modus(true);
  if (location.hash) naarAnker(location.hash.slice(1));

  if (!EMBED) { vulForm(); if (!heeft()) { var d = $('sv-profiel'); if (d) d.open = true; } }
  toon();

  var omslag = $('sv-omslag');
  if (omslag) {
    var foto = BOEK.querySelector('.sv-foto'), standaard = foto.getAttribute('src');
    omslag.addEventListener('change', function () {
      var f = omslag.files[0]; if (!f) return;
      var u = URL.createObjectURL(f), i = new Image();
      i.onload = function () {
        var c = document.createElement('canvas'), s = Math.min(1, 1600 / i.width); c.width = Math.round(i.width * s); c.height = Math.round(i.height * s);
        c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); foto.src = c.toDataURL('image/jpeg', 0.86); URL.revokeObjectURL(u); melding('Eigen omslagfoto geplaatst (wordt niet bewaard).');
      };
      i.onerror = function () { foto.src = standaard; melding('Deze foto kan niet worden gelezen; de standaardfoto blijft staan.'); };
      i.src = u;
    });
    $('sv-omslag-weg').addEventListener('click', function () { foto.src = standaard; omslag.value = ''; });
  }
})();
