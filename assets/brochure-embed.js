/* Brochure bladeren in een iframe: pagina's uit de PDF, gegevens van de adviseur uit de link. Slaat niets op. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var LIJST = JSON.parse($('be-data').textContent), q = new URLSearchParams(location.search), P = {};
  ['n', 'k', 't', 'e', 'w', 'a', 'kvk', 'afm', 'lu'].forEach(function (k) { P[k] = (q.get(k) || '').slice(0, k === 'a' ? 160 : 300); });
  P.r = q.get('r') === '1';
  var b = LIJST.filter(function (x) { return x.s === q.get('b'); })[0] || LIJST[0];
  var heeft = !!(P.n || P.k || P.t || P.e), pdf = null, huidig = 1, totaal = 0, bezig = false, wacht = null;
  var canvas = $('be-canvas'), vel = $('be-vel'), contact = $('be-contact');
  document.title = b.t; $('be-titel').textContent = b.t;
  $('be-pdf').href = 'brochures/' + b.s + '.pdf';
  function el(tag, cls, txt) { var x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; }
  function schoon(v) { return (v || '').replace(/^\s*(kvk|afm)[\s:.-]*/i, '').trim(); }

  if (heeft) {
    var k = $('be-kantoor');
    if (/^https:\/\//.test(P.lu)) { var i = new Image(); i.alt = 'Logo ' + (P.k || P.n); i.src = P.lu; i.onerror = function () { i.remove(); }; k.appendChild(i); }
    k.appendChild(el('span', 'sv-rol', P.r ? 'Jouw Erkend Hypothecair Planner' : 'Jouw hypotheekadviseur'));
    k.appendChild(el('strong', '', P.n || P.k));
    var r = []; if (P.n && P.k) r.push(P.k);
    r = r.concat((P.a || '').split(/\n/)).concat([[P.t, P.e].filter(Boolean).join(' · '), (P.w || '').replace(/^https?:\/\//, '').replace(/\/$/, '')]).filter(Boolean);
    r.forEach(function (x) { k.appendChild(document.createElement('br')); k.appendChild(document.createTextNode(x)); });
    var ka = [schoon(P.kvk) ? 'KvK ' + schoon(P.kvk) : '', schoon(P.afm) ? 'AFM ' + schoon(P.afm) : ''].filter(Boolean).join(' · ');
    if (ka) k.appendChild(el('span', 'sv-kvk', ka));
    var kn = $('be-knoppen');
    if (P.t) { var a1 = el('a', 'be-knop', 'Bel ' + P.t); a1.href = 'tel:' + P.t.replace(/[^\d+]/g, ''); kn.appendChild(a1); }
    if (P.e) { var a2 = el('a', 'be-knop be-l', 'Mail ons'); a2.href = 'mailto:' + P.e + '?subject=' + encodeURIComponent('Vraag over de brochure ' + b.t); kn.appendChild(a2); }
    $('be-contact-t').textContent = 'In deze brochure lees je de hoofdlijnen. Wat het voor jouw situatie betekent, bespreken wij graag persoonlijk met je.';
  }

  function teken(n) {
    if (bezig) { wacht = n; return; }
    bezig = true;
    pdf.getPage(n).then(function (pg) {
      var basis = pg.getViewport({ scale: 1 }), breed = Math.min(vel.clientWidth, 900), dpr = Math.min(window.devicePixelRatio || 1, 2);
      var vp = pg.getViewport({ scale: breed / basis.width * dpr });
      canvas.width = Math.round(vp.width); canvas.height = Math.round(vp.height);
      canvas.style.width = breed + 'px'; canvas.style.height = Math.round(breed * basis.height / basis.width) + 'px';
      canvas.setAttribute('aria-label', b.t + ', pagina ' + n + ' van ' + pdf.numPages);
      return pg.render({ canvasContext: canvas.getContext('2d'), viewport: vp }).promise;
    }).then(klaar, klaar);
    function klaar() { bezig = false; if (wacht !== null) { var w = wacht; wacht = null; teken(w); } }
  }
  function toon(n) {
    huidig = Math.max(1, Math.min(totaal, n));
    var slot = heeft && huidig === totaal;
    canvas.hidden = slot; contact.hidden = !slot;
    if (!slot) teken(huidig);
    $('be-teller').textContent = huidig + ' / ' + totaal;
    $('be-vorige').disabled = huidig === 1; $('be-volgende').disabled = huidig === totaal;
    window.scrollTo(0, 0);
  }
  $('be-vorige').addEventListener('click', function () { toon(huidig - 1); });
  $('be-volgende').addEventListener('click', function () { toon(huidig + 1); });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowRight' || ev.key === 'PageDown') { toon(huidig + 1); ev.preventDefault(); }
    if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { toon(huidig - 1); ev.preventDefault(); }
  });
  var x0 = null, y0 = 0;
  vel.addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
  vel.addEventListener('touchend', function (ev) {
    if (x0 === null) return; var dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) toon(huidig + (dx < 0 ? 1 : -1));
  }, { passive: true });
  var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(function () { if (pdf && !canvas.hidden) teken(huidig); }, 200); });

  pdfjsLib.GlobalWorkerOptions.workerSrc = 'assets/vendor/pdf.worker.min.js';
  pdfjsLib.getDocument('brochures/' + b.s + '.pdf').promise.then(function (d) {
    pdf = d; totaal = d.numPages + (heeft ? 1 : 0); $('be-laad').hidden = true; toon(1);
  }, function () { $('be-laad').textContent = 'De brochure kan niet worden geladen. Gebruik de knop "Download PDF".'; });
})();
