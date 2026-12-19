/* Gegevens van de adviseur als bestand downloaden en weer uploaden.
   Zelfde indeling als op Consumenten marketing (localStorage 'finrecht-marketing-v1'). */
window.NVHPProfiel = (function () {
  'use strict';
  var SLEUTEL = 'finrecht-marketing-v1';
  function lees() { try { var o = JSON.parse(localStorage.getItem(SLEUTEL) || '{}'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } }
  function naam(o) { return ((o.n || o.k || 'adviseur') + '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'adviseur'; }
  function download() {
    var o = lees();
    if (!o.n && !o.k && !o.e && !o.t && !o.logo) return 'leeg';
    var d = new Date(), dag = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
    var b = new Blob([JSON.stringify(o, null, 1)], { type: 'application/json' }), a = document.createElement('a');
    a.href = URL.createObjectURL(b); a.download = 'nvhp-marketinggegevens-' + naam(o) + '-' + dag + '.json';
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    return 'ok';
  }
  function upload(f, klaar) {
    if (!f) return;
    if (f.size > 3 * 1024 * 1024) { klaar('Dit bestand is te groot voor een gegevensbestand.'); return; }
    var r = new FileReader();
    r.onload = function () {
      var o;
      try { o = JSON.parse(r.result); } catch (e) { klaar('Dit is geen geldig gegevensbestand.'); return; }
      if (!o || typeof o !== 'object' || Array.isArray(o) || !['n', 'k', 't', 'e', 'w', 'logo'].some(function (k) { return typeof o[k] === 'string' && o[k]; })) { klaar('In dit bestand staan geen gegevens van een adviseur.'); return; }
      var schoon = {};
      Object.keys(o).forEach(function (k) {
        var v = o[k];
        if (k === 'logo' || k === 'foto') { if (typeof v === 'string' && /^data:image\/(png|jpeg|webp);base64,/.test(v)) schoon[k] = v; }
        else if (typeof v === 'string') schoon[k] = v.slice(0, k === 'a' ? 160 : 300);
        else if (typeof v === 'boolean') schoon[k] = v;
        else if (k === 'teksten' && v && typeof v === 'object') schoon[k] = v;
      });
      try { localStorage.setItem(SLEUTEL, JSON.stringify(schoon)); } catch (e) { klaar('Opslaan lukt niet in deze browser (privévenster of opslag vol).'); return; }
      klaar('');
    };
    r.onerror = function () { klaar('Het bestand kan niet worden gelezen.'); };
    r.readAsText(f);
  }
  return { download: download, upload: upload };
})();
