/* Persoonlijke adviseurspagina: gegevens uit de link (n, k, t, e, w, lu, r), onderwerpen naar de klantpagina's. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var q = new URLSearchParams(location.search), P = {};
  ['n', 'k', 't', 'e', 'w', 'lu', 'r'].forEach(function (k) { P[k] = (q.get(k) || '').slice(0, 300); });
  var url = function (u) { return /^https?:\/\//i.test(u) ? u : ''; };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var wie = P.k || P.n || 'Je hypotheekadviseur';
  document.title = wie + ' | Hypotheekinformatie';
  var door = [];
  [['n', P.n], ['k', P.k], ['t', P.t], ['e', P.e], ['w', url(P.w)]].forEach(function (p) { if (p[1]) door.push(p[0] + '=' + encodeURIComponent(p[1])); });
  var qs = door.length ? '?' + door.join('&') : '';

  $('ad-kop').innerHTML = (url(P.lu) ? '<img class="ad-logo" src="' + esc(P.lu) + '" alt="' + esc(wie) + '" onerror="this.remove()">' : '') +
    '<div class="ad-naam"><strong>' + esc(wie) + '</strong>' + (P.k && P.n ? '<span>' + esc(P.n) + '</span>' : '') + '</div>';
  var c = [];
  if (P.t) c.push('<a class="ad-knop" href="tel:' + esc(P.t.replace(/[^\d+]/g, '')) + '">Bel ' + esc(P.t) + '</a>');
  if (P.e) c.push('<a class="ad-knop ad-l" href="mailto:' + esc(P.e) + '?subject=' + encodeURIComponent('Vraag over mijn hypotheek') + '">Mail ' + esc(P.e) + '</a>');
  if (url(P.w)) c.push('<a class="ad-knop ad-l" href="' + esc(P.w) + '" target="_blank" rel="noopener">Naar de website</a>');
  $('ad-intro').innerHTML = '<h1>Alles over je hypotheek, op één plek</h1><p>Een hypotheek loopt vaak dertig jaar mee. Hieronder vind je uitleg over de belangrijkste onderwerpen. Heb je een vraag of wil je een afspraak maken? ' +
    (P.n ? esc(P.n) + ' denkt' : 'We denken') + ' graag met je mee.' + (P.r ? ' ' + (P.n ? esc(P.n) + ' is' : 'Wij zijn') + ' Erkend Hypothecair Planner bij de NVHP.' : '') + '</p>' +
    (c.length ? '<div class="ad-knoppen">' + c.join('') + '</div>' : '');
  var L = JSON.parse($('ad-data').textContent);
  $('ad-grid').innerHTML = L.map(function (x) {
    return '<a class="ad-kaart" href="' + esc(x.u + qs) + '"><img src="' + esc(x.img) + '" alt="" loading="lazy" width="400" height="215"><span class="ad-sk">' + (x.soort === 'brochure' ? 'Brochure' : 'Actueel') + '</span><h3>' + esc(x.t) + '</h3><p>' + esc(x.kort) + '</p></a>';
  }).join('');
  $('ad-rek').href = 'rekenhulp.html' + location.search;
})();
