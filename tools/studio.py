"""Marketingstudio: extra marketingmaterialen met eigen naam en logo, alles in de browser.
Ook de rekenhulp (rekenhulp.html) en de persoonlijke adviseurspagina (adviseur.html)."""
import json, os, re
from bouw import pagina, e, R, SITE, profielbestand_html
from studio_data import FOTOS, THEMA, BRIEVEN, CHECKLISTS, PLANNER

MAANDEN = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']


def items():
    t = open(os.path.join(R, 'consumenten-marketing.html'), encoding='utf-8').read()
    d = json.loads(re.search(r'<script id="mk-data" type="application/json">(.*?)</script>', t, re.S).group(1))
    uit = []
    for x in d:
        th = THEMA.get(x['s'])
        if not th:
            continue
        uit.append({'s': x['s'], 't': x['t'], 'kicker': x.get('kicker', ''), 'kort': x['kort'], 'u': x['u'], 'soort': x['soort'], **th})
    return uit


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


PROFIEL = '''<section class="card" aria-labelledby="st-prof"><h2 class="card-h" id="st-prof">Jouw gegevens</h2>
<p class="st-uitleg">Vul je gegevens één keer in. Ze worden alleen op dit apparaat bewaard en ook gebruikt bij de brochures en de consumentenberichten.</p>
<div class="br-form">
<label>Naam adviseur<input id="st-n" autocomplete="name" maxlength="80" placeholder="Jan Jansen"></label>
<label>Naam kantoor<input id="st-k" autocomplete="organization" maxlength="80" placeholder="Jansen Hypotheekadvies"></label>
<label>Telefoon<input id="st-t" autocomplete="tel" maxlength="40" placeholder="06 12345678"></label>
<label>E-mail<input id="st-e" type="email" autocomplete="email" maxlength="80" placeholder="jan@jansenadvies.nl"></label>
<label>Website<input id="st-w" type="url" autocomplete="url" maxlength="120" placeholder="https://www.jansenadvies.nl"></label>
<label>Logo-URL (voor je online pagina)<input id="st-lu" type="url" maxlength="300" placeholder="https://www.jouwsite.nl/logo.png"></label>
<label>KvK-nummer<input id="st-kvk" inputmode="numeric" maxlength="20" placeholder="12345678"></label>
<label>AFM-vergunningnummer<input id="st-afm" inputmode="numeric" maxlength="20" placeholder="12012345"></label>
<label class="br-breed">Adres<textarea id="st-a" rows="2" maxlength="160" placeholder="Hoofdstraat 1&#10;1234 AB Plaats"></textarea></label>
<label class="br-check"><input id="st-r" type="checkbox"> Ik ben Erkend Hypothecair Planner (EHP)</label>
</div>
<div class="br-beelden">
 <div class="br-beeld"><p class="br-lbl">Logo</p><div class="br-vak" id="st-logo-vak">Geen logo</div>
  <label class="btn-n br-up">Logo uploaden<input id="st-logo" type="file" accept="image/png,image/jpeg,image/webp" class="sr"></label>
  <button type="button" class="br-weg" id="st-logo-weg">Logo verwijderen</button></div>
 <div class="br-beeld"><p class="br-lbl">Foto</p><div class="br-vak br-rond" id="st-foto-vak">Geen foto</div>
  <label class="btn-n br-up">Foto uploaden<input id="st-foto" type="file" accept="image/png,image/jpeg,image/webp" class="sr"></label>
  <button type="button" class="br-weg" id="st-foto-weg">Foto verwijderen</button></div>
</div>
<p class="br-status" id="st-status" role="status" aria-live="polite"></p>
{PB}
</section>'''


def blok(id_, titel, tekst, inhoud):
    return f'<section class="card st-blok" id="{id_}" aria-labelledby="{id_}-h"><h2 class="card-h" id="{id_}-h">{e(titel)}</h2><p class="st-uitleg">{tekst}</p>{inhoud}</section>'


def bouw():
    it = items()
    opties = ''.join(f'<option value="{i}">{e(x["t"])}</option>' for i, x in enumerate(it))
    fopties = ''.join(f'<option value="{k}">{e(v)}</option>' for k, v in FOTOS.items())
    data = {'items': it, 'fotos': FOTOS, 'brieven': BRIEVEN, 'checklists': CHECKLISTS,
            'planner': [{'m': m, 's': s, 'r': r} for m, s, r in PLANNER], 'site': SITE}
    kies = f'''<div class="st-kies">
<label>Onderwerp<select id="st-item">{opties}</select></label>
<label>Foto<select id="st-fotokeuze"><option value="">Passend bij het onderwerp</option>{fopties}</select></label>
</div>'''
    knop = lambda id_, t, cls='btn-n': f'<button type="button" class="{cls}" id="{id_}">{t}</button>'
    blokken = [
        blok('st-carrousel', 'LinkedIn-carrousel', 'Een swipebare reeks van zes dia’s (1080 × 1350) als PDF. Upload die bij een LinkedIn-bericht als document.',
             '<div class="st-voorbeeld st-rij" id="st-car-vb"></div><div class="st-knoppen">' + knop('st-car-pdf', 'Download carrousel (PDF)') + '</div>'),
        blok('st-story', 'Instagram- en WhatsApp-story', 'Staande afbeelding (1080 × 1920) voor je story, met je naam en contactgegevens.',
             '<div class="st-voorbeeld"><canvas id="st-story-c" width="1080" height="1920" class="st-c-story"></canvas></div><div class="st-knoppen">' + knop('st-story-png', 'Download story (PNG)') + knop('st-story-deel', 'Delen', 'btn-l') + '</div>'),
        blok('st-flyer', 'Flyer met QR-code (A5)', 'Een flyer om neer te leggen of mee te geven. De QR-code opent de klantpagina over dit onderwerp, met jouw gegevens.',
             '<div class="st-voorbeeld"><canvas id="st-flyer-c" width="1240" height="1748" class="st-c-a"></canvas></div><div class="st-knoppen">' + knop('st-flyer-pdf', 'Download flyer (PDF)') + '</div>'),
        blok('st-mail', 'Banner voor je e-mailhandtekening', 'Een banner (600 × 150) die je onder je handtekening zet, met een link naar de klantpagina over dit onderwerp.',
             '<div class="st-voorbeeld"><canvas id="st-mail-c" width="1200" height="300" class="st-c-mail"></canvas></div><div class="st-knoppen">' + knop('st-mail-png', 'Download banner (PNG)') + knop('st-mail-html', 'Kopieer banner met link', 'btn-l') + '</div>'),
        blok('st-nb', 'Blok voor je nieuwsbrief', 'Een kant-en-klaar blok met afbeelding, tekst en knop. Plak het in Mailchimp, Laposta, Outlook of je eigen nieuwsbrief.',
             '<div class="st-nb-vb" id="st-nb-vb"></div><div class="st-knoppen">' + knop('st-nb-kopie', 'Kopieer nieuwsbriefblok') + knop('st-nb-code', 'Kopieer HTML-code', 'btn-l') + '</div>'),
        blok('st-video', 'Script voor een korte video', 'Een opzet voor een video van 30 tot 60 seconden voor LinkedIn, Instagram of je website. Pas het gerust aan naar je eigen woorden.',
             '<textarea id="st-video-t" class="st-tekst" rows="12"></textarea><div class="st-knoppen">' + knop('st-video-kopie', 'Kopieer script') + '</div>'),
    ]
    review = blok('st-review', 'Kaartje voor een review', 'Een kaartje (A6) met een QR-code naar jouw reviewpagina, bijvoorbeeld op Google of Advieskeuze. Geef het mee na afloop van een traject.',
                  '<div class="br-form"><label class="br-breed">Link naar je reviewpagina<input id="st-rev-u" type="url" maxlength="400" placeholder="https://g.page/r/…/review"></label></div>'
                  '<div class="st-voorbeeld"><canvas id="st-rev-c" width="1240" height="1748" class="st-c-a"></canvas></div><div class="st-knoppen">'
                  + knop('st-rev-pdf', 'Download kaartje (PDF)') + knop('st-rev-png', 'Download als afbeelding', 'btn-l') + '</div>'
                  '<p class="st-let">Let op: beloon klanten niet voor een review en vraag niet alleen tevreden klanten. Dat is misleidend (ACM).</p>')
    brf = ''.join(f'<option value="{i}">{e(b["t"])}</option>' for i, b in enumerate(BRIEVEN))
    brieven = blok('st-brief', 'Klantbrieven', 'Een brief op je eigen briefpapier, als PDF of als tekst om in je eigen systeem te plakken.',
                   f'<div class="br-form"><label>Brief<select id="st-brief-k">{brf}</select></label><label>Naam klant<input id="st-brief-n" maxlength="80" placeholder="Familie De Vries"></label></div>'
                   '<div class="st-voorbeeld"><canvas id="st-brief-c" width="1240" height="1754" class="st-c-a"></canvas></div><div class="st-knoppen">'
                   + knop('st-brief-pdf', 'Download brief (PDF)') + knop('st-brief-kopie', 'Kopieer tekst', 'btn-l') + '</div>')
    chf = ''.join(f'<option value="{i}">{e(c["t"])}</option>' for i, c in enumerate(CHECKLISTS))
    checklists = blok('st-check', 'Checklists voor klanten', 'Handige afvinklijsten met je eigen gegevens, als PDF om te mailen of te printen.',
                      f'<div class="br-form"><label class="br-breed">Checklist<select id="st-check-k">{chf}</select></label></div>'
                      '<div class="st-voorbeeld"><canvas id="st-check-c" width="1240" height="1754" class="st-c-a"></canvas></div><div class="st-knoppen">'
                      + knop('st-check-pdf', 'Download checklist (PDF)') + '</div>')
    rij = ''.join(f'<tr><th scope="row">{MAANDEN[m-1].capitalize()}</th><td>{e(r)}</td><td><button type="button" class="st-link" data-s="{e(s)}">{e(next((x["t"] for x in it if x["s"] == s), s))}</button></td></tr>' for m, s, r in PLANNER)
    planner = blok('st-plan', 'Jaarplanner 2027', 'Elke maand één onderwerp, afgestemd op het seizoen. Klik op een onderwerp om de materialen hierboven te maken, of zet de planning in je agenda.',
                   f'<div class="st-tabel"><table><thead><tr><th>Maand</th><th>Aanleiding</th><th>Onderwerp</th></tr></thead><tbody>{rij}</tbody></table></div>'
                   '<div class="st-knoppen">' + knop('st-plan-ics', 'Zet in je agenda (.ics)') + '</div>')
    online = blok('st-online', 'Je eigen online pagina en rekenhulp', 'Twee pagina’s met jouw gegevens die je kunt delen of op je eigen website zet. Je gegevens staan in de link; er wordt niets opgeslagen op een server.',
                  '<div class="st-online"><div><h3>Persoonlijke pagina</h3><p>Al je brochures en onderwerpen op één pagina, met je contactgegevens. Zet de link in je e-mailhandtekening of LinkedIn-profiel.</p>'
                  '<input id="st-pag-u" class="st-url" readonly aria-label="Link naar je persoonlijke pagina"><div class="st-knoppen"><a class="btn-n" id="st-pag-open" target="_blank" rel="noopener">Bekijk je pagina</a>' + knop('st-pag-kopie', 'Kopieer link', 'btn-l') + '</div></div>'
                  '<div><h3>Rekenhulp maandlasten</h3><p>Een eenvoudige rekenhulp die annuïtair, lineair en aflossingsvrij vergelijkt, met jouw gegevens. Te delen als link of in te sluiten op je website.</p>'
                  '<input id="st-rek-u" class="st-url" readonly aria-label="Link naar je rekenhulp"><div class="st-knoppen"><a class="btn-n" id="st-rek-open" target="_blank" rel="noopener">Bekijk rekenhulp</a>' + knop('st-rek-kopie', 'Kopieer link', 'btn-l') + knop('st-rek-embed', 'Kopieer insluitcode', 'btn-l') + '</div></div></div>'
                  '<p class="st-let">Logo op deze pagina’s: alleen via de logo-URL hierboven, want een geüpload logo past niet in een link.</p>')
    profiel = PROFIEL.replace('{PB}', profielbestand_html('st'))
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Marketingstudio</h1>
<div class="intro-box"><p>Maak in een paar klikken marketingmateriaal met je eigen naam, logo en contactgegevens: een LinkedIn-carrousel, een story, een flyer met QR-code, een banner voor je e-mail, een nieuwsbriefblok, een videoscript, klantbrieven, checklists en een reviewkaartje. Alles wordt in je eigen browser gemaakt; er gaat niets naar een server.</p></div>
<nav class="st-inhoud" aria-label="Onderdelen"><a href="#st-carrousel">Carrousel</a><a href="#st-story">Story</a><a href="#st-flyer">Flyer</a><a href="#st-mail">E-mailbanner</a><a href="#st-nb">Nieuwsbrief</a><a href="#st-video">Videoscript</a><a href="#st-review">Reviewkaartje</a><a href="#st-brief">Klantbrieven</a><a href="#st-check">Checklists</a><a href="#st-plan">Jaarplanner</a><a href="#st-online">Online pagina en rekenhulp</a></nav>
{profiel}
<div class="status-bar" role="note"><p><strong>Let op: jij bent verantwoordelijk voor wat je verstuurt.</strong> Vermeld alleen de titel Erkend Hypothecair Planner als je die titel daadwerkelijk voert. Controleer de teksten voordat je ze gebruikt; ze zijn algemeen en geen advies voor een individuele klant.</p></div>
<section class="card st-onderwerp" aria-labelledby="st-ow"><h2 class="card-h" id="st-ow">Kies een onderwerp</h2><p class="st-uitleg">Dit onderwerp gebruiken de carrousel, story, flyer, e-mailbanner, nieuwsbrief en het videoscript. De foto’s komen van hypothecairplanner.nl.</p>{kies}</section>
{''.join(blokken)}
{review}
{brieven}
{checklists}
{planner}
{online}
<div class="mk-toast" id="st-toast" role="status" aria-live="polite"></div>
</div></section>
<script id="st-data" type="application/json">{js(data)}</script>'''
    scripts = '<script src="assets/profielbestand.js?v=' + _v('assets/profielbestand.js') + '"></script>\n<script src="assets/vendor/qrcode.js?v=1.4.4"></script>\n<script src="assets/vendor/pdf-lib.min.js"></script>\n<script src="assets/studio.js?v=' + _v('assets/studio.js') + '"></script>'
    pagina('marketingstudio.html', 'Marketingstudio', 'Maak marketingmateriaal met je eigen naam en logo: LinkedIn-carrousel, story, flyer met QR-code, e-mailbanner, nieuwsbriefblok, videoscript, klantbrieven, checklists en een reviewkaartje.',
           'Marketingstudio', None, [('Marketingstudio', None)], inhoud, scripts=scripts,
           og={'kicker': 'Marketingstudio', 'titel': 'Marketingmateriaal met je eigen naam en logo', 'sub': 'Carrousel, story, flyer, e-mailbanner, nieuwsbrief, klantbrieven en checklists'})
    import bouw as _b
    _b.OG.append({'naam': 'rekenhulp', 'kicker': 'Rekenhulp', 'titel': 'Wat kost een hypotheek per maand?', 'sub': 'Annuïtair, lineair en aflossingsvrij vergeleken'})
    _b.OG.append({'naam': 'adviseur', 'kicker': 'Je hypotheekadviseur', 'titel': 'Alles over je hypotheek, op één plek', 'sub': 'Brochures en uitleg van de NVHP, met de contactgegevens van je adviseur'})
    _b.OG.append({'naam': 'consumenten-marketing', 'kicker': 'Consumenten marketing', 'titel': 'Consumenten marketing met eigen naam en logo', 'sub': 'Kant-en-klare berichten en afbeeldingen bij de NVHP-brochures en -thema’s'})
    bouw_rekenhulp()
    bouw_adviseur(it)


def _v(p):
    import hashlib
    try:
        return hashlib.md5(open(os.path.join(R, p), 'rb').read()).hexdigest()[:8]
    except OSError:
        return '1'


def bouw_rekenhulp():
    """Losse rekenhulp zonder site-kop, zodat hij ook in een iframe past."""
    s = f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rekenhulp maandlasten hypotheek</title>
<meta name="description" content="Vergelijk de bruto maandlasten van een annuïteitenhypotheek, lineaire hypotheek en aflossingsvrije hypotheek. Indicatief, geen advies.">
<meta name="robots" content="noindex,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="NVHP"><meta property="og:locale" content="nl_NL">
<meta property="og:title" content="Wat kost een hypotheek per maand?"><meta property="og:description" content="Vergelijk de bruto maandlasten van een annuïteitenhypotheek, lineaire hypotheek en aflossingsvrije hypotheek. Indicatief, geen advies.">
<meta property="og:url" content="{SITE}rekenhulp.html"><meta property="og:image" content="{SITE}assets/img/og/rekenhulp.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@500;700&family=Ruda:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/rekenhulp.css?v={_v('assets/rekenhulp.css')}">
</head><body>
<main class="rh">
<header class="rh-kop" id="rh-kop"></header>
<h1>Wat kost een hypotheek per maand?</h1>
<p class="rh-intro">Vul het bedrag, de rente en de looptijd in. Je ziet direct de bruto maandlasten van drie hypotheekvormen.</p>
<form class="rh-form" onsubmit="return false">
<label>Hypotheekbedrag<span class="rh-in"><span>€</span><input id="rh-b" inputmode="numeric" value="300.000" aria-describedby="rh-bt"></span></label>
<label>Rente per jaar<span class="rh-in"><input id="rh-r" inputmode="decimal" value="4,0"><span>%</span></span></label>
<label>Looptijd<span class="rh-in"><input id="rh-l" inputmode="numeric" value="30"><span>jaar</span></span></label>
</form>
<div class="rh-uit" id="rh-uit" aria-live="polite"></div>
<p class="rh-let"><strong>Indicatie, geen advies.</strong> Bruto bedragen vóór hypotheekrenteaftrek, zonder kosten, verzekeringen en rentewijzigingen. De rente vul je zelf in en is geen aanbod. Of en hoeveel je kunt lenen hangt af van je persoonlijke situatie. Sinds 2013 is de hypotheekrente alleen aftrekbaar als je de lening in maximaal 30 jaar minimaal annuïtair aflost.</p>
<div class="rh-contact" id="rh-contact"></div>
<p class="rh-bron">Rekenhulp via de <a href="https://www.hypothecairplanner.nl" target="_blank" rel="noopener">NVHP</a></p>
</main>
<script src="assets/rekenhulp.js?v={_v('assets/rekenhulp.js')}"></script>
</body></html>
'''
    open(os.path.join(R, 'rekenhulp.html'), 'w', encoding='utf-8').write(s)


def bouw_adviseur(it):
    lijst = [{'s': x['s'], 't': x['t'], 'kort': x['kort'], 'u': x['u'], 'soort': x['soort'], 'img': 'assets/img/marketing/foto/' + x['s'] + '.jpg'} for x in it]
    s = f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Je hypotheekadviseur</title>
<meta name="description" content="Informatie over hypotheken en wonen van je hypotheekadviseur, met de brochures van de NVHP.">
<meta name="robots" content="noindex,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="NVHP"><meta property="og:locale" content="nl_NL"><meta property="og:title" content="Alles over je hypotheek, op één plek"><meta property="og:description" content="Uitleg over hypotheken en wonen, met de brochures van de NVHP en de contactgegevens van je adviseur.">
<meta property="og:url" content="{SITE}adviseur.html"><meta property="og:image" content="{SITE}assets/img/og/adviseur.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@500;700&family=Ruda:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/rekenhulp.css?v={_v('assets/rekenhulp.css')}">
</head><body class="ad-body">
<header class="ad-kop"><div class="ad-in" id="ad-kop"></div></header>
<main class="ad">
<section class="ad-intro" id="ad-intro"></section>
<h2>Lees meer over</h2>
<div class="ad-grid" id="ad-grid"></div>
<section class="ad-rek"><h2>Wat kost een hypotheek per maand?</h2><p>Vergelijk de bruto maandlasten van drie hypotheekvormen.</p><a class="ad-knop" id="ad-rek">Naar de rekenhulp</a></section>
</main>
<footer class="ad-voet"><p>De brochures zijn gemaakt door de <a href="https://www.hypothecairplanner.nl" target="_blank" rel="noopener">Nederlandse Vereniging van Hypothecair Planners</a>. Deze pagina is opgesteld door de adviseur hierboven; de NVHP is niet verantwoordelijk voor de gegevens van de adviseur.</p></footer>
<script id="ad-data" type="application/json">{js(lijst)}</script>
<script src="assets/adviseur.js?v={_v('assets/adviseur.js')}"></script>
</body></html>
'''
    open(os.path.join(R, 'adviseur.html'), 'w', encoding='utf-8').write(s)
