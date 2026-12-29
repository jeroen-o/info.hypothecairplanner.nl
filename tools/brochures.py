"""Brochurepagina: NVHP-brochures met persoonlijke versie (gegevens adviseur in de PDF)."""
import json, os, subprocess, hashlib

def _v(p):
    return hashlib.md5(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), p), 'rb').read()).hexdigest()[:8]

from bouw import pagina, e, R, N, profielbestand_html

# slug, titel (zoals op hypothecairplanner.nl), thema
BROCHURES = [
    ('funderingsrisico-eigen-woning', "Funderingsrisico's eigen woning"),
    ('laten-we-gaan-bouwen', 'Laten we gaan bouwen!'),
    ('echtscheiding-hypotheek', 'Echtscheiding en de gevolgen voor je hypotheek'),
    ('aflossingsvrije-hypotheek', 'De aflossingsvrije hypotheek'),
    ('aflossing-hypotheek', 'De aflossing van je hypotheek'),
    ('duurzaam-verbouwen', 'Duurzaam verbouwen'),
    ('omdat-het-om-jouw-toekomst-gaat', 'Omdat het om jouw toekomst gaat'),
    ('huren-of-kopen', 'Woning: huren of kopen?'),
    ('maandlasten-huishouding', 'Passen de maandlasten in jouw financiële huishouding?'),
    ('hypotheek-onderhoud', 'Je hypotheek is jouw en onze blijvende aandacht waard'),
    ('ondernemer-hypotheek', 'De ondernemer en "zijn" hypotheek'),
    ('schenking-familie', 'Schenking vanuit familie voor de eigen woning'),
    ('gedragscode', 'Waarom de NVHP gedragscode van belang is'),
    ('familiehypotheek-brochure', 'Familiehypotheek'),
]

def paginas(slug):
    try:
        o = subprocess.run(['pdfinfo', os.path.join(R, 'brochures', slug + '.pdf')], capture_output=True, text=True).stdout
        return int([l for l in o.splitlines() if l.startswith('Pages:')][0].split()[1])
    except Exception:
        return 0

def ruimte(slug):
    """Meet op de voorkant (pt vanaf onder) de onderkant van de foto en de bovenkant van de voettekst."""
    import glob, tempfile
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm', '-r', '72', '-png', '-f', '1', '-l', '1', os.path.join(R, 'brochures', slug + '.pdf'), d + '/m'], check=True)
        im = Image.open(glob.glob(d + '/m*.png')[0]).convert('RGB'); W, H = im.size; px = im.load()
        leeg = lambda y: all(min(px[x, y]) >= 248 for x in range(40, 556))
        y = H - 1
        while y > 0 and leeg(y): y -= 1
        while y > 0 and not leeg(y): y -= 1
        vb = y
        while y > 0 and leeg(y): y -= 1
        return {'fo': H - y, 'vb': H - vb}

def mb(slug):
    return os.path.getsize(os.path.join(R, 'brochures', slug + '.pdf')) / 1e6

def bouw():
    kaarten = []
    data = []
    for i, (s, t) in enumerate(BROCHURES):
        n = paginas(s)
        data.append(dict({'s': s, 't': t}, **ruimte(s)))
        kaarten.append(f'''<article class="br-kaart">
  <div class="br-cover"><img src="brochures/cover/{s}.jpg" alt="Voorkant: {e(t)}" width="360" height="509" loading="lazy"></div>
  <div class="br-body"><h3>{e(t)}</h3><p class="br-meta">{n} pagina's · PDF · {('%.1f' % mb(s)).replace('.', ',')} MB</p>
  <div class="br-knoppen"><button type="button" class="btn-n br-maak" data-i="{i}">Persoonlijke brochure</button>
  <a class="br-org" href="brochures/{s}.pdf" download>Origineel</a></div></div>
</article>''')
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Brochures: eerdere versies</h1>
<div class="status-bar" role="note"><p>Dit zijn de eerdere versies. De actuele brochures staan op <a href="brochures.html">Brochures met eigen naam en logo</a>.</p></div>
<div class="intro-box"><p class="kicker">Brochures van de NVHP</p><p>De Nederlandse Vereniging van Hypothecair Planners heeft over een aantal thema’s digitale brochures ontwikkeld. In deze brochures wordt, ten behoeve van de consument, een bepaald thema op hoofdlijnen toegelicht. Daarbij wordt telkens ook aangegeven wat de extra waarde is die een Erkend Hypothecair Planner voor de consument bij het betreffende onderwerp kan hebben.</p></div>
<section class="card" aria-labelledby="br-geb"><h2 class="card-h" id="br-geb">Gebruik van brochures</h2>
<p>Leden van de NVHP mogen deze brochures zonder aanvullende kosten gebruiken. Het staat leden dus vrij deze brochures naar specifieke relaties te zenden of om één of meer van de brochures te plaatsen op de eigen site.</p>
<p><strong>Nieuw: maak de brochure persoonlijk.</strong> Vul hieronder je gegevens in. Met de knop <em>Persoonlijke brochure</em> krijg je de PDF met jouw logo en contactkaart op de voorkant en een eigen contactpagina achteraan. Alles gebeurt in je eigen browser: je gegevens gaan niet naar de NVHP of naar een andere partij.</p>
<p class="br-noot">*De brochures zijn met zorg samengesteld maar de NVHP aanvaardt geen aansprakelijkheid voor de inhoud of juistheid van de brochures.</p></section>

<section class="card" aria-labelledby="br-prof"><h2 class="card-h" id="br-prof">Jouw gegevens</h2>
<div class="br-form">
<label>Naam adviseur<input id="br-n" autocomplete="name" maxlength="80" placeholder="Jan Jansen"></label>
<label>Naam kantoor<input id="br-k" autocomplete="organization" maxlength="80" placeholder="Jansen Hypotheekadvies"></label>
<label>Telefoon<input id="br-t" autocomplete="tel" maxlength="40" placeholder="06 12345678"></label>
<label>E-mail<input id="br-e" type="email" autocomplete="email" maxlength="80" placeholder="jan@jansenadvies.nl"></label>
<label>Website<input id="br-w" type="url" autocomplete="url" maxlength="120" placeholder="https://www.jansenadvies.nl"></label>
<label>KvK-nummer<input id="br-kvk" inputmode="numeric" maxlength="20" placeholder="12345678"></label>
<label>AFM-vergunningnummer<input id="br-afm" inputmode="numeric" maxlength="20" placeholder="12012345"></label>
<label class="br-breed">Adres<textarea id="br-a" rows="2" maxlength="160" placeholder="Hoofdstraat 1&#10;1234 AB Plaats"></textarea></label>
<label class="br-check"><input id="br-r" type="checkbox"> Ik ben Erkend Hypothecair Planner (EHP)</label>
</div>
<div class="br-beelden">
 <div class="br-beeld"><p class="br-lbl">Logo</p><div class="br-vak" id="br-logo-vak">Geen logo</div>
  <label class="btn-n br-up">Logo uploaden<input id="br-logo" type="file" accept="image/png,image/jpeg,image/webp" class="sr"></label>
  <label class="br-url">of logo-URL<input id="br-lu" type="url" maxlength="300" placeholder="https://www.jouwsite.nl/logo.png"></label>
  <button type="button" class="br-weg" id="br-logo-weg">Logo verwijderen</button></div>
 <div class="br-beeld"><p class="br-lbl">Foto</p><div class="br-vak br-rond" id="br-foto-vak">Geen foto</div>
  <label class="btn-n br-up">Foto uploaden<input id="br-foto" type="file" accept="image/png,image/jpeg,image/webp" class="sr"></label>
  <button type="button" class="br-weg" id="br-foto-weg">Foto verwijderen</button></div>
</div>
<div class="br-opties">
<label class="br-check"><input id="br-voor" type="checkbox" checked> Logo en contactkaart op de voorkant</label>
<label class="br-check"><input id="br-achter" type="checkbox" checked> Contactpagina achteraan toevoegen</label>
</div>
<p class="br-status" id="br-status" role="status" aria-live="polite"></p>
<p class="br-noot">Je gegevens worden alleen op dit apparaat bewaard en ook gebruikt op de pagina <a href="consumenten-marketing.html">Consumenten marketing met eigen naam en logo</a>. <button type="button" class="br-weg" id="br-wis">Gegevens wissen</button></p>
{profielbestand_html('br')}
</section>

<div class="status-bar" role="note"><p><strong>Let op: jij bent verantwoordelijk voor wat je verstuurt.</strong> Vermeld alleen de titel Erkend Hypothecair Planner als je die titel daadwerkelijk voert, en controleer je gegevens voordat je de brochure deelt.</p></div>

<div class="br-grid">
{chr(10).join(kaarten)}
</div>

<section class="card" aria-labelledby="br-web-h"><h2 class="card-h" id="br-web-h">Brochures op je eigen website (bladeren in een iframe)</h2>
<p>Zet een brochure op je eigen website. Bezoekers bladeren er pagina voor pagina doorheen en eindigen bij jouw contactgegevens. Je gegevens zitten in de link zelf; bij de bezoeker wordt niets opgeslagen.</p>
<div class="br-web">
<label>Brochure<select id="br-web-b">{''.join(f'<option value="{e(s)}">{e(t)}</option>' for s, t in BROCHURES)}</select></label>
<label>Hoogte<select id="br-web-h2"><option value="700">700 px</option><option value="900" selected>900 px</option><option value="1200">1200 px</option></select></label>
</div>
<label class="br-web-code">Insluitcode (iframe)<textarea id="br-web-code" rows="4" readonly></textarea></label>
<div class="pb-knoppen"><button type="button" class="btn-n" id="br-web-kopie">Insluitcode kopiëren</button><button type="button" class="btn-l" id="br-web-link">Link kopiëren</button><a class="btn-l" id="br-web-voorbeeld" href="brochure-embed.html" target="_blank" rel="noopener">Voorbeeld bekijken</a></div>
<p class="br-noot">Een geüpload logo of een foto past niet in een link. Wil je je logo in de ingesloten brochure, vul dan hierboven bij <em>logo-URL</em> het webadres van je logo in (beginnend met https://). Plak de insluitcode in een HTML-blok van je website.</p>
</section>
<div class="mk-toast" role="status" aria-live="polite" id="br-toast"></div>
</div></section>'''
    scripts = ('<script id="br-data" type="application/json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'
               '<script src="assets/vendor/pdf-lib.min.js"></script>\n<script src="assets/profielbestand.js?v=1"></script>\n<script src="assets/brochure.js?v=6"></script>\n')
    emb = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brochure</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://info.hypothecairplanner.nl/brochures-oud.html">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/stapvoorstap.css?v={_v('assets/stapvoorstap.css')}">
</head>
<body class="be">
<div class="sv-embed-balk"><h1 id="be-titel">Brochure</h1><a id="be-pdf" href="#" target="_blank" rel="noopener">Download PDF</a></div>
<main class="be-vel" id="be-vel"><p class="be-laad" id="be-laad" role="status">De brochure wordt geladen…</p>
<canvas id="be-canvas" role="img" hidden></canvas>
<section class="be-contact" id="be-contact" hidden><p class="sv-kicker">Tot slot</p><h2>Heb je vragen?</h2><p id="be-contact-t"></p><div class="sv-kantoor" id="be-kantoor"></div><div class="be-knoppen" id="be-knoppen"></div></section>
</main>
<nav class="sv-blader" aria-label="Bladeren"><button type="button" id="be-vorige">&lsaquo; Vorige</button><span class="sv-teller" id="be-teller" aria-live="polite"></span><button type="button" id="be-volgende">Volgende &rsaquo;</button></nav>
<script id="be-data" type="application/json">{json.dumps([dict(s=s, t=t) for s, t in BROCHURES], ensure_ascii=False)}</script>
<script src="assets/vendor/pdf.min.js"></script>
<script src="assets/brochure-embed.js?v={_v('assets/brochure-embed.js')}"></script>
</body>
</html>
'''
    open(os.path.join(R, 'brochure-embed.html'), 'w', encoding='utf-8').write(emb)
    pagina('brochures-oud.html', 'Brochures: eerdere versies', 'De eerdere versies van de NVHP-brochures, ook als persoonlijke PDF met je eigen naam, logo, foto en contactgegevens.',
           None, None, [('Brochures: eerdere versies', None)], inhoud, scripts=scripts,
           og={'kicker': 'Brochures', 'titel': 'NVHP-brochures met jouw naam en logo', 'sub': f'{len(BROCHURES)} brochures · ook als persoonlijke PDF met jouw naam, logo en foto', 'covers': ['brochures/cover/%s.jpg' % s for s, _ in BROCHURES[:3]]})
