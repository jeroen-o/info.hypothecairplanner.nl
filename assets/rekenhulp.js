/* Rekenhulp maandlasten – annuïtair, lineair en aflossingsvrij. Adviseursgegevens uit de link (n, k, t, e, w, lu, r). */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var q = new URLSearchParams(location.search), P = {};
  ['n', 'k', 't', 'e', 'w', 'lu', 'r'].forEach(function (k) { P[k] = (q.get(k) || '').slice(0, 300); });
  var url = function (u) { return /^https?:\/\//i.test(u) ? u : ''; };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var EUR = new Intl.NumberFormat('nl-NL', { style: 'currency', currency: 'EUR', minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var EUR0 = new Intl.NumberFormat('nl-NL', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
  var NUM = new Intl.NumberFormat('nl-NL');
  function getal(s) { s = String(s).replace(/[^\d,.-]/g, ''); if (s.indexOf(',') >= 0) s = s.replace(/\./g, '').replace(',', '.'); else s = s.replace(/\./g, ''); var v = parseFloat(s); return isFinite(v) ? v : 0; }

  // kop en contact
  var kop = '';
  if (url(P.lu)) kop += '<img class="rh-logo" src="' + esc(P.lu) + '" alt="' + esc(P.k || P.n || 'Logo') + '" onerror="this.remove()">';
  else if (!P.n && !P.k) kop += '<img class="rh-logo" src="assets/img/nvhp-logo.png" alt="NVHP">';
  if (P.k || P.n) kop += '<div class="rh-wie"><strong>' + esc(P.k || P.n) + '</strong>' + (P.k && P.n ? '<span>' + esc(P.n) + (P.r ? ', Erkend Hypothecair Planner' : '') + '</span>' : '') + '</div>';
  $('rh-kop').innerHTML = kop;
  var c = [];
  if (P.t) c.push('<a class="rh-knop" href="tel:' + esc(P.t.replace(/[^\d+]/g, '')) + '">Bel ' + esc(P.t) + '</a>');
  if (P.e) c.push('<a class="rh-knop rh-l" href="mailto:' + esc(P.e) + '?subject=' + encodeURIComponent('Vraag over mijn hypotheek') + '">Mail ' + esc(P.e) + '</a>');
  if (url(P.w)) c.push('<a class="rh-knop rh-l" href="' + esc(P.w) + '" target="_blank" rel="noopener">Website</a>');
  if (c.length) $('rh-contact').innerHTML = '<p><strong>Wil je weten wat je echt kunt lenen en wat bij je past?</strong> ' + (P.n ? esc(P.n) + ' helpt' : 'We helpen') + ' je graag.</p><div class="rh-knoppen">' + c.join('') + '</div>';

  function reken() {
    var B = getal($('rh-b').value), R = getal($('rh-r').value), L = Math.round(getal($('rh-l').value));
    if (B <= 0 || L <= 0 || L > 50 || R < 0 || R > 20) { $('rh-uit').innerHTML = '<p class="rh-fout">Vul een bedrag, een rente tussen 0 en 20% en een looptijd tussen 1 en 50 jaar in.</p>'; return; }
    var r = R / 100 / 12, n = L * 12;
    var ann = r ? B * r / (1 - Math.pow(1 + r, -n)) : B / n;
    var linEerst = B / n + B * r, linLaatst = B / n + (B / n) * r;
    var vrij = B * r;
    var rows = [
      ['Annuïteitenhypotheek', EUR.format(ann), 'Elke maand hetzelfde bruto bedrag. In het begin betaal je vooral rente, later vooral aflossing.', EUR0.format(ann * n - B), EUR0.format(0)],
      ['Lineaire hypotheek', EUR.format(linEerst), 'Je lost elke maand hetzelfde bedrag af. De lasten beginnen hoger en dalen tot ' + EUR.format(linLaatst) + ' in de laatste maand.', EUR0.format(r * B * (n + 1) / 2), EUR0.format(0)],
      ['Aflossingsvrije hypotheek', EUR.format(vrij), 'Je betaalt alleen rente. Aan het einde staat de hele lening nog open. Voor nieuwe leningen is de rente niet aftrekbaar.', EUR0.format(vrij * n), EUR0.format(B)]
    ];
    $('rh-uit').innerHTML = '<div class="rh-kaarten">' + rows.map(function (x) {
      return '<div class="rh-kaart"><h2>' + x[0] + '</h2><p class="rh-bedrag">' + x[1] + '<span> bruto per maand' + (x[0].indexOf('Lineair') === 0 ? ' (eerste maand)' : '') + '</span></p><p>' + x[2] + '</p><dl><dt>Totaal rente over ' + NUM.format(L) + ' jaar</dt><dd>' + x[3] + '</dd><dt>Schuld aan het einde</dt><dd>' + x[4] + '</dd></dl></div>';
    }).join('') + '</div>';
  }
  $('rh-b').addEventListener('input', function () { // duizendtallen tonen
    var pos = this.value.length - this.selectionStart, v = Math.round(getal(this.value));
    this.value = v ? NUM.format(v) : ''; try { this.setSelectionRange(this.value.length - pos, this.value.length - pos); } catch (e) {}
    reken();
  });
  ['rh-r', 'rh-l'].forEach(function (id) { $(id).addEventListener('input', reken); });
  reken();
})();
