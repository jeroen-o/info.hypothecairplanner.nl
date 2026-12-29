"""Stap voor stap uitleg over een hypotheek (editie 2027), in de stijl van het Handboek NVHP-brochures."""
import json, os, re, hashlib, subprocess, base64
from bouw import pagina, e, R, profielbestand_html

VERSIE = '2027.1'
DISCLAIMER = ('Deze brochure geeft algemene informatie op basis van de regelgeving en tarieven zoals bekend op 1 januari 2027. '
              'Het is geen persoonlijk advies. Aan de inhoud kunnen geen rechten worden ontleend. '
              'Laat je eigen situatie toetsen door een Erkend Hypothecair Planner.')

INLEIDING = '''<p>Bij het kopen van een woning en het financieren daarvan komt er heel veel kijken. Er moeten beslissingen worden genomen over grote bedragen. Beslissingen die vaak meer dan 30 jaar een belangrijke invloed hebben op het financiële huishouden.</p>
<p>Naast de spanning of de financiering lukt, komen er allerlei nieuwe begrippen op tafel waar je nog nooit eerder van hebt gehoord. Begrippen zoals &ldquo;hoofdelijke aansprakelijkheid&rdquo;, &ldquo;loan to value&rdquo; en &ldquo;rentevaste periode&rdquo;.</p>
<p>Als jouw financieel adviseur is het onze taak jou in deze periode te begeleiden en je te helpen bij het vinden van een financiering die past bij jouw specifieke situatie. Met als hoofddoel dat de financiering ook op langere termijn verantwoord is.</p>
<p>Wij hebben daarom dit boekje gemaakt. Hierin behandelen wij stap voor stap de begrippen die je tijdens het financieringstraject tegen kunt komen, zo eenvoudig mogelijk beschreven. Dit boekje geeft algemene informatie en is geen persoonlijk advies. Heb je concrete vragen over jouw eigen financiering, leg die dan gerust aan ons voor.</p>'''

SLOT = '''<p>Ons kantoor is elke dag bezig met het begeleiden van onze relaties bij de financiering van hun woning. Jij en jouw partner krijgen hier tijdens jullie leven misschien maar twee of drie keer mee te maken. Natuurlijk is dan alles nieuw en vaak ingewikkeld.</p>
<p>Wij helpen je graag, met als doel dat je lang zonder financiële zorgen in een mooie woning kunt wonen.</p>
<ul class="sv-lijst"><li>Wil je meer weten over hypotheken?</li><li>Wil je weten wat jouw mogelijkheden zijn?</li></ul>
<p>Je kunt ons altijd bellen of mailen.</p>'''

HART = 'kl<span class="sv-hart" aria-hidden="true">&#9829;</span><span class="sr">o</span>pt'


def _slot(html):
    """Versleutelt de inhoud (AES-256-CBC, sleutel uit tools/slot.json); de pagina ontgrendelt in de browser met het wachtwoord."""
    s = json.load(open(os.path.join(R, 'tools/slot.json')))
    data = ('<!--ok-->' + html).encode('utf-8')
    iv = hashlib.sha256(data).digest()[:16]
    c = subprocess.run(['openssl', 'enc', '-aes-256-cbc', '-K', s['sleutel'], '-iv', iv.hex()], input=data, capture_output=True, check=True).stdout
    return (f'<script type="application/octet-stream" id="sv-slot" data-salt="{s["salt"]}" data-n="{s["iteraties"]}">' + base64.b64encode(iv + c).decode() + '</script>')


POORT = '''<div class="sv-poort" id="sv-poort"><form id="sv-poort-f" autocomplete="off"><h1>Deze pagina is beveiligd</h1>
<p>Vul het wachtwoord in om deze pagina te openen.</p>
<label for="sv-ww">Wachtwoord</label><input id="sv-ww" type="password" required autofocus>
<button type="submit" class="btn-n">Openen</button><p class="sv-poort-m" id="sv-poort-m" role="alert"></p></form></div>
<div id="sv-kluis"></div>'''


def beveilig(inhoud, lijst=()):
    """Zet de inhoud van een pagina achter het wachtwoord; geeft (inhoud, scripts) voor pagina()."""
    return ('<section class="band top"><div class="wrap">' + POORT + _slot(inhoud) + '</div></section>',
            f'<script src="assets/slot.js?v={_v("assets/slot.js")}" data-scripts="{",".join(lijst)}" data-onthoud="1"></script>')


def pdfcode():
    """Niet te raden achtervoegsel voor pdf-bestanden waarnaar alleen vanuit beveiligde pagina's wordt gelinkt."""
    return hashlib.sha256((json.load(open(os.path.join(R, 'tools/slot.json')))['sleutel'] + 'pdf').encode()).hexdigest()[:10]


def _v(p):
    return hashlib.md5(open(os.path.join(R, p), 'rb').read()).hexdigest()[:8]


def bouw():
    d = json.load(open(os.path.join(R, 'tools/stapvoorstap_data.json'), encoding='utf-8'))
    ic, H = d['iconen'], d['hoofdstukken']
    rs = d['rentes']; half = (len(rs) + 1) // 2
    cel = lambda r: f'<td>{e(r[0])}</td><td class="r">{e(r[1])}</td>' if r else '<td></td><td></td>'
    rente = ('<table class="sv-tabel sv-rente"><thead><tr><th scope="col">Rentevast</th><th scope="col" class="r">Rente (fictief)</th>'
             '<th scope="col">Rentevast</th><th scope="col" class="r">Rente (fictief)</th></tr></thead><tbody>' +
             ''.join('<tr>' + cel(rs[i]) + cel(rs[i + half] if i + half < len(rs) else None) + '</tr>' for i in range(half)) + '</tbody></table>')
    toc, hst = [], []
    for i, c in enumerate(H, 1):
        h = c['h'].replace('<!--pagina-->', '').replace('<div class="rente" id="rentetabel"></div>', rente)
        h = h.replace('class="pijl"', 'class="sv-lijst"').replace('class="rond"', 'class="sv-lijst"')
        h = re.sub(r'<p class="citaat">', '<p class="sv-citaat">', h)
        h = re.sub(r'<table class="(schijven|fiscaal)">', r'<table class="sv-tabel \1">', h)
        toc.append(f'<li><a href="#h{i}"><span class="sv-nr">{i}</span><span>{c["t"]}</span></a></li>')
        hst.append(f'<article class="sv-h" id="h{i}"><header class="sv-kop"><p class="sv-kicker">Hoofdstuk {i}</p>'
                   f'<h2>{c["t"]}</h2><span class="sv-icoon" aria-hidden="true">{ic.get(c["i"], ic["huis"])}</span></header>'
                   f'<div class="sv-tekst">{h}</div><p class="sv-terug"><a href="#sv-inhoud">Naar de inhoudsopgave</a></p></article>')
    profiel = f'''<details class="sv-profiel" id="sv-profiel"><summary><span>Jouw gegevens in dit boekje</span><span class="sv-status" id="sv-status">Nog geen gegevens ingevuld</span></summary>
<div class="sv-form">
<p class="sv-uitleg">Je naam, kantoor en contactgegevens komen op de omslag en in het kantoorblok achterin. Ze worden alleen in deze browser bewaard en niet verzonden, en ook gebruikt bij de brochures en de consumentenberichten.</p>
<div class="sv-velden">
<label>Naam adviseur<input id="sv-n" autocomplete="name" maxlength="80" placeholder="Jan Jansen"></label>
<label>Naam kantoor<input id="sv-k" autocomplete="organization" maxlength="80" placeholder="Jansen Hypotheekadvies"></label>
<label>Telefoon<input id="sv-t" autocomplete="tel" maxlength="40" placeholder="06 12345678"></label>
<label>E-mail<input id="sv-e" type="email" autocomplete="email" maxlength="80" placeholder="jan@jansenadvies.nl"></label>
<label>Website<input id="sv-w" type="url" autocomplete="url" maxlength="120" placeholder="https://www.jansenadvies.nl"></label>
<label>Logo-URL<input id="sv-lu" type="url" maxlength="300" placeholder="https://www.jouwsite.nl/logo.png"></label>
<label>KvK-nummer<input id="sv-kvk" inputmode="numeric" maxlength="20" placeholder="12345678"></label>
<label>AFM-vergunningnummer<input id="sv-afm" inputmode="numeric" maxlength="20" placeholder="12012345"></label>
<label class="sv-breed">Adres<textarea id="sv-a" rows="2" maxlength="160" placeholder="Hoofdstraat 1&#10;1234 AB Plaats"></textarea></label>
</div>
<div class="sv-rij"><label class="btn-n sv-up">Logo uploaden<input id="sv-logo" type="file" accept="image/png,image/jpeg,image/webp,image/svg+xml" class="sr"></label><button type="button" class="btn-l" id="sv-logo-weg">Logo verwijderen</button></div>
<label class="sv-check"><input id="sv-r" type="checkbox"> Ik voer de titel Erkend Hypothecair Planner (EHP)</label>
<p class="sv-waarschuw"><strong>Let op:</strong> vink dit alleen aan als je de titel daadwerkelijk voert. Onterecht titelgebruik is misleidend en tuchtrechtelijk aanspreekbaar. Je bent zelf verantwoordelijk voor wat je verstuurt.</p>
{profielbestand_html('sv')}
</div></details>'''
    kantoor = '<div class="sv-kantoor" data-kantoor><p class="sv-leeg">Vul hierboven je gegevens in; dan staat hier je kantoorblok.</p></div>'
    boek = f'''<div class="sv-boek" id="sv-boek">
<div class="sv-lees"><select id="sv-spring" aria-label="Ga naar hoofdstuk"><option value="">Ga naar hoofdstuk…</option></select><button type="button" id="sv-modus">Doorlopend lezen</button></div>
<section class="sv-cover">
<div class="sv-cover-kop"><img class="sv-nvhp" src="assets/img/nvhp-logo-hr.png" alt="NVHP – Nederlandse Vereniging van Hypothecair Planners" width="220" height="114"><span class="sv-kantoorlogo" data-logo></span></div>
<p class="sv-kicker">Editie 2027</p>
<h1>Stap voor stap uitleg over een hypotheek</h1>
<p class="sv-sub">Alles wat je wilt weten over het afsluiten van een hypotheek.</p>
<ul class="sv-chips"><li>Kopen en financieren</li><li>31 onderwerpen</li><li>Editie 2027</li></ul>
<img class="sv-foto" src="assets/img/hp/adviesgesprek.jpg" alt="Een stel zit met een adviseur op de bank in de woonkamer en bekijkt papieren" width="1600" height="1067">
<div class="sv-cover-voet"><p class="sv-payoff">Voor een hypotheek die {HART}</p>{kantoor}</div>
</section>
<section class="sv-blad"><p class="sv-kicker">Over dit boekje</p><h2>Inleiding</h2><div class="sv-tekst">{INLEIDING}
<aside class="sv-blok"><p class="sv-blok-k">Tip</p><p>Je kunt dit boekje in zijn geheel lezen, maar ook per hoofdstuk, wanneer er een vraag bij je opkomt over een van de onderwerpen. Is iets niet duidelijk? Bel of mail ons gerust.</p></aside></div></section>
<section class="sv-blad" id="sv-inhoud"><p class="sv-kicker">31 hoofdstukken</p><h2>Inhoudsopgave</h2><ol class="sv-toc">{''.join(toc)}</ol></section>
{''.join(hst)}
<section class="sv-blad sv-slot"><p class="sv-kicker">Tot slot</p><h2>Heb je vragen?</h2><div class="sv-tekst">{SLOT}</div>
{kantoor}
<p class="sv-disclaimer">{DISCLAIMER}</p>
<p class="sv-versie">Versie {VERSIE} · december 2026. De genoemde bedragen en normen zijn die van 2027.</p>
<div class="sv-uitgave"><div><strong>Een uitgave van de Nederlandse Vereniging van Hypothecair Planners</strong><br>De Wel 14-16, 3871 MV Hoevelaken</div><p>…die {HART}</p></div>
</section>
<nav class="sv-blader" id="sv-blader" aria-label="Bladeren"><button type="button" id="sv-vorige">&lsaquo; Vorige</button><span class="sv-teller" id="sv-teller" aria-live="polite"></span><button type="button" id="sv-volgende">Volgende &rsaquo;</button></nav>
</div>'''
    web = '''<details class="sv-profiel sv-web" id="sv-web"><summary><span>Op je eigen website (iframe of link)</span><span class="sv-status">Insluitcode met je eigen gegevens</span></summary>
<div class="sv-form">
<p class="sv-uitleg">Zet het boekje op je eigen website, met je naam, kantoor en contactgegevens erin. Bezoekers lezen het daar online en kunnen het afdrukken of als PDF bewaren. Je gegevens zitten in de link zelf; er wordt niets opgeslagen bij de bezoeker.</p>
<label class="sv-code">Insluitcode (iframe)<textarea id="sv-iframe" rows="4" readonly></textarea></label>
<div class="sv-rij"><button type="button" class="btn-n" id="sv-iframe-kopie">Insluitcode kopiëren</button><label class="sv-hoogte">Hoogte <select id="sv-iframe-h"><option value="700">700 px</option><option value="900" selected>900 px</option><option value="1200">1200 px</option></select></label></div>
<label class="sv-code">Link naar je persoonlijke boekje<input id="sv-link" readonly></label>
<div class="sv-rij"><button type="button" class="btn-l" id="sv-link-kopie">Link kopiëren</button><a class="btn-l" id="sv-voorbeeld" href="stap-voor-stap-embed.html" target="_blank" rel="noopener">Voorbeeld bekijken</a></div>
<p class="sv-noot-k">Een geüpload logo past niet in een link. Wil je je logo in het ingesloten boekje, vul dan hierboven bij <em>Logo-URL</em> het webadres van je logo in (beginnend met https://). Plak de insluitcode in een HTML-blok van je website (bijvoorbeeld WordPress: blok "Aangepaste HTML").</p>
</div></details>'''
    inhoud = f'''<section class="band top"><div class="wrap">
<div class="sv-balk"><p class="sv-balk-t">Online te lezen, af te drukken en als PDF te bewaren met je eigen naam en logo.</p>
<button type="button" class="btn-mint" id="sv-print">Afdrukken of PDF maken</button></div>
{profiel}
{web}
{boek}
</div></section>'''
    global PROFIEL, WEB
    PROFIEL, WEB = profiel, web
    lijst = [f'assets/profielbestand.js?v={_v("assets/profielbestand.js")}', f'assets/stapvoorstap.js?v={_v("assets/stapvoorstap.js")}']
    inhoud = ('<section class="band top"><div class="wrap">' + POORT + _slot(inhoud) + '</div></section>')
    kop = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap" rel="stylesheet">\n'
           f'<link rel="stylesheet" href="assets/stapvoorstap.css?v={_v("assets/stapvoorstap.css")}">')
    scripts = f'<script src="assets/slot.js?v={_v("assets/slot.js")}" data-scripts="{",".join(lijst)}" data-onthoud="1"></script>'
    pagina('stap-voor-stap.html', 'Stap voor stap uitleg over een hypotheek',
           'Stap voor stap uitleg over een hypotheek, editie 2027: 31 onderwerpen van leennormen en rentevastperiode tot NHG, hypotheekrenteaftrek, samenlevingscontract en hypotheekfraude. Met je eigen naam en logo af te drukken of als PDF te bewaren.',
           None, None, [('Stap voor stap', None)], inhoud, extra_kop=kop, scripts=scripts,
           og={'kicker': 'Editie 2027', 'titel': 'Stap voor stap uitleg over een hypotheek', 'sub': '31 onderwerpen, met je eigen naam en logo'})
    css = f'assets/stapvoorstap.css?v={_v("assets/stapvoorstap.css")}'
    js = f'assets/stapvoorstap.js?v={_v("assets/stapvoorstap.js")}'
    emb = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stap voor stap uitleg over een hypotheek</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://info.hypothecairplanner.nl/stap-voor-stap.html">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css}">
</head>
<body class="sv-embed">
{POORT}
{_slot('<div class="sv-embed-balk"><span>Stap voor stap uitleg over een hypotheek · editie 2027</span><button type="button" id="sv-print">Afdrukken of PDF</button></div><p class="sv-embed-melding" id="sv-status" role="status" aria-live="polite"></p>' + boek)}
<script src="assets/slot.js?v={_v("assets/slot.js")}" data-scripts="{js}"></script>
</body>
</html>
'''
    open(os.path.join(R, 'stap-voor-stap-embed.html'), 'w', encoding='utf-8').write(emb)
