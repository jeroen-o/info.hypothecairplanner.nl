/* Wachtwoordpoort: de inhoud staat versleuteld in de pagina en wordt in de browser ontgrendeld. */
(function () {
  'use strict';
  var me = document.currentScript, blob = document.getElementById('sv-slot'), f = document.getElementById('sv-poort-f'), m = document.getElementById('sv-poort-m');
  var onthoud = me.getAttribute('data-onthoud') === '1', SLEUTEL = 'nvhp-slot-' + location.pathname;
  function hex(h) { var a = new Uint8Array(h.length / 2); for (var i = 0; i < a.length; i++) a[i] = parseInt(h.substr(i * 2, 2), 16); return a; }
  function naarHex(b) { return Array.prototype.map.call(new Uint8Array(b), function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
  function b64(s) { var r = atob(s), a = new Uint8Array(r.length); for (var i = 0; i < r.length; i++) a[i] = r.charCodeAt(i); return a; }
  function afleiden(ww) {
    var t = new TextEncoder().encode(ww.trim().toLowerCase().replace(/\s+/g, ' '));
    return crypto.subtle.importKey('raw', t, 'PBKDF2', false, ['deriveBits']).then(function (k) {
      return crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: hex(blob.getAttribute('data-salt')), iterations: +blob.getAttribute('data-n') }, k, 256);
    });
  }
  function open(bits) {
    var d = b64(blob.textContent.trim());
    return crypto.subtle.importKey('raw', bits, 'AES-CBC', false, ['decrypt']).then(function (k) {
      return crypto.subtle.decrypt({ name: 'AES-CBC', iv: d.slice(0, 16) }, k, d.slice(16));
    }).then(function (p) {
      var html = new TextDecoder().decode(p);
      if (html.indexOf('<!--ok-->') !== 0) throw new Error('fout');
      document.getElementById('sv-kluis').innerHTML = html.slice(9);
      document.getElementById('sv-poort').remove();
      if (onthoud) { try { sessionStorage.setItem(SLEUTEL, naarHex(bits)); } catch (e) {} }
      var lijst = (me.getAttribute('data-scripts') || '').split(',').filter(Boolean);
      (function volgende() { if (!lijst.length) return; var s = document.createElement('script'); s.src = lijst.shift(); s.onload = volgende; document.body.appendChild(s); })();
    });
  }
  f.addEventListener('submit', function (ev) {
    ev.preventDefault(); m.textContent = '';
    afleiden(document.getElementById('sv-ww').value).then(open).catch(function () { m.textContent = 'Dit wachtwoord klopt niet. Probeer het opnieuw.'; });
  });
  if (onthoud) { try { var b = sessionStorage.getItem(SLEUTEL); if (b) open(hex(b).buffer).catch(function () { sessionStorage.removeItem(SLEUTEL); }); } catch (e) {} }
})();
