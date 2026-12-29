"""Brochures volgens het Handboek NVHP-brochures: leesbare tekst, vaste opbouw, personalisatie, bladeren, afdrukken en insluiten."""
import json, os
from bouw import pagina, e, R
import stapvoorstap as sv
from brochures import BROCHURES

EXTRA = ['overwaarde-opnemen']  # brochures die alleen in de handboekopzet bestaan

VERSIE = '2027.1'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap" rel="stylesheet">')
BIJSCHRIFT = 'Dit is geen aanbod en geen prognose. Tarieven, normen en bedragen wijzigen jaarlijks; jouw uitkomst hangt af van je eigen situatie.'
SLOT = ('Deze brochure schetst de hoofdlijnen. Wat het thema voor jou betekent, hangt af van jouw situatie en je plannen. '
        'Die bespreken wij graag persoonlijk met je. Bel of mail ons voor een afspraak.')

HULP = '''<details class="sv-profiel hb-hulp" id="hb-hulp"><summary><span>Zo werkt deze pagina</span><span class="sv-status">Korte handleiding in vijf stappen</span></summary>
<div class="hb-hulp-in">
<h3>1. Lezen</h3>
<ul><li>Blader met <em>Vorige</em> en <em>Volgende</em> onderaan, met de pijltjestoetsen, of door te vegen op je telefoon.</li>
<li>Met <em>Ga naar pagina…</em> spring je direct naar een onderdeel.</li>
<li><em>Doorlopend lezen</em> toont alle pagina’s onder elkaar.</li></ul>
<h3>2. Je eigen gegevens invullen</h3>
<ul><li>Klap <em>Jouw gegevens in deze brochure</em> open en vul naam adviseur, naam kantoor, telefoon, e-mail, website, adres, KvK- en AFM-nummer in.</li>
<li>Upload je logo, of vul een logo-URL in.</li>
<li>Kies eventueel een eigen omslagfoto. Die wordt niet bewaard en geldt alleen voor deze afdruk.</li>
<li>Vink de titel Erkend Hypothecair Planner alleen aan als je die voert.</li>
<li>Je gegevens verschijnen direct op de omslag en op de laatste pagina. Ze worden alleen in je eigen browser bewaard en gelden ook voor de andere brochures.</li></ul>
<h3>3. Afdrukken of als PDF bewaren</h3>
<ul><li>Klik op <em>Afdrukken of PDF maken</em>. Er opent een nieuw venster met het afdrukscherm.</li>
<li>Kies daar je printer, of <em>Opslaan als PDF</em>.</li>
<li><em>PDF zonder kantoorgegevens</em> geeft de algemene versie van de NVHP.</li></ul>
<h3>4. Op je eigen website zetten</h3>
<ul><li>Klap <em>Op je eigen website (iframe of link)</em> open.</li>
<li>Kopieer de insluitcode en plak die in je website, of deel de persoonlijke link.</li>
<li>Een geüpload logo past niet in een link; gebruik daarvoor de logo-URL.</li></ul>
<h3>5. Gegevens meenemen</h3>
<ul><li>Met <em>Gegevens downloaden</em> bewaar je je gegevens als bestand.</li>
<li>Met <em>Gegevens uploaden</em> zet je ze terug op een ander apparaat of na het wissen van je browser.</li></ul>
</div></details>'''


M = 'assets/img/marketing/foto/'
FOTO = {  # omslagbeeld per brochure, met een alt-tekst die beschrijft wat er te zien is
    'aflossing-hypotheek': (M + 'aflossing-hypotheek.jpg', 'Een lachend stel voor een vrijstaand huis met een gazon'),
    'aflossingsvrije-hypotheek': (M + 'aflossingsvrije-hypotheek.jpg', 'Twee mensen lopen hand in hand over een stoep in een woonstraat'),
    'duurzaam-verbouwen': ('assets/img/hp/zonnepanelen.jpg', 'Een bakstenen woning met zonnepanelen op het pannendak'),
    'echtscheiding-hypotheek': (M + 'echtscheiding-hypotheek.jpg', 'Een vrouw kijkt peinzend naar beneden'),
    'familiehypotheek-brochure': ('assets/img/hp/gezin.jpg', 'Een gezin met twee kinderen rent lachend door de duinen'),
    'funderingsrisico-eigen-woning': ('assets/img/hp/fundering.jpg', 'Een man bekijkt gehurkt de fundering van een bakstenen woning'),
    'gedragscode': (M + 'gedragscode.jpg', 'Een man en een vrouw kijken lachend in de camera'),
    'huren-of-kopen': (M + 'huren-of-kopen.jpg', 'Een vrouw staat met een kop thee bij de voordeur van een woning'),
    'hypotheek-onderhoud': (M + 'hypotheek-onderhoud.jpg', 'Een vrouw bekijkt met een vergrootglas twee kleine modelhuisjes op tafel'),
    'laten-we-gaan-bouwen': (M + 'laten-we-gaan-bouwen.jpg', 'Een woning in aanbouw met steigers tegen een blauwe lucht'),
    'maandlasten-huishouding': (M + 'maandlasten-huishouding.jpg', 'Twee lachende kinderen liggen samen met hun ouders op de grond'),
    'omdat-het-om-jouw-toekomst-gaat': (M + 'omdat-het-om-jouw-toekomst-gaat.jpg', 'Een stel staat voor een woning; de man houdt een sleutelbos omhoog'),
    'ondernemer-hypotheek': (M + 'ondernemer-hypotheek.jpg', 'Een man zit aan tafel te bellen met een kop koffie voor zich'),
    'overwaarde-opnemen': ('assets/img/hp/overwaarde-stel.jpg', 'Een ouder stel staat lachend naast elkaar in een bos'),
    'schenking-familie': (M + 'schenking-familie.jpg', 'Een stel tussen verhuisdozen; de man houdt een duimstok omhoog'),
}


def tabel(t, cls=''):
    kop = ''.join(f'<th scope="col"{" class=r" if i else ""}>{e(k)}</th>' for i, k in enumerate(t['kop']))
    rij = ''.join('<tr>' + ''.join(f'<td{" class=r" if i else ""}>{e(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in t['rijen'])
    if t.get('som'): rij = rij[::-1].replace('<tr>'[::-1], '<tr class="hb-som">'[::-1], 1)[::-1]
    return f'<table class="sv-tabel {cls}">' + (f'<thead><tr>{kop}</tr></thead>' if any(t['kop']) else '') + f'<tbody>{rij}</tbody></table>'


def blok(b):
    if 'h' in b: return f'<h3>{e(b["h"])}</h3>'
    if 'p' in b: return f'<p>{e(b["p"])}</p>'
    if 'ul' in b: return '<ul class="sv-lijst">' + ''.join(f'<li>{e(x)}</li>' for x in b['ul']) + '</ul>'
    if 'blok' in b:
        ps = b['blok']['p'] if isinstance(b['blok']['p'], list) else [b['blok']['p']]
        return f'<aside class="sv-blok"><p class="sv-blok-k">{e(b["blok"]["k"])}</p>' + ''.join(f'<p>{e(x)}</p>' for x in ps) + '</aside>'
    if 'bijschrift' in b: return f'<p class="hb-bijschrift"><strong>{e(b["bijschrift"]["k"])}</strong> {e(b["bijschrift"]["p"])}</p>'
    if 'check' in b: return '<ul class="hb-check">' + ''.join(f'<li>{e(x)}</li>' for x in b['check']) + '</ul>'
    if 'knoppen' in b: return '<ul class="sv-lijst">' + ''.join(f'<li><strong>{e(k["t"])}.</strong> {e(k["p"])}</li>' for k in b['knoppen']) + '</ul>'
    if 'twee' in b: return '<div class="hb-twee">' + ''.join(f'<div><p class="sv-blok-k">{e(k["k"])}</p><ul class="sv-lijst">' + ''.join(f'<li>{e(x)}</li>' for x in k['ul']) + '</ul></div>' for k in b['twee']) + '</div>'
    if 'mom' in b: return '<ol class="hb-mom">' + ''.join(f'<li><span class="hb-nr" aria-hidden="true">{n}</span><div><h3>{e(x["t"])}</h3><p>{e(x["p"])}</p></div></li>' for n, x in enumerate(b['mom'], 1)) + '</ol>'
    if 'tabel' in b: return tabel(b['tabel'])
    return ''


def boek(d, foto):
    kantoor = '<div class="sv-kantoor" data-kantoor><p class="sv-leeg">Vul hierboven je gegevens in; dan staat hier je kantoorblok.</p></div>'
    blad = lambda kicker, kop, inhoud, extra='': f'<section class="sv-blad{extra}"><p class="sv-kicker">{e(kicker)}</p><h2>{e(kop)}</h2><div class="sv-tekst">{inhoud}</div></section>'
    if 'paginas' in d: return boek_vrij(d, foto, kantoor, blad)
    i, m, v, c, p = d['inleiding'], d['momenten'], d['voorbeeld'], d['checklist'], d['planner']
    bladen = [blad('Inleiding', i['kop'], ''.join(f'<p>{e(x)}</p>' for x in i['p']) + f'<aside class="sv-blok"><p class="sv-blok-k">Tip</p><p>{e(i["tip"])}</p></aside>')]
    bladen += [blad(u['kicker'], u['kop'], ''.join(blok(b) for b in u['blokken'])) for u in d['uitleg']]
    bladen.append(blad('De momenten', m['kop'], f'<p>{e(m["intro"])}</p><ol class="hb-mom">' + ''.join(
        f'<li><span class="hb-nr" aria-hidden="true">{n}</span><div><h3>{e(x["t"])}</h3><p>{e(x["p"])}</p></div></li>' for n, x in enumerate(m['items'], 1)) + '</ol>'))
    vb = f'<p>{e(v["intro"])}</p>' + (tabel(v['tabel'], 'hb-vb') if v.get('tabel') else '')
    vb += f'<p class="hb-bijschrift"><strong>Fictief voorbeeld.</strong> Aannames: {e(v["aannames"])} {BIJSCHRIFT}</p><p>{e(v["uitkomst"])}</p>'
    vb += '<h3>Knoppen waaraan te draaien valt</h3><ul class="sv-lijst">' + ''.join(f'<li><strong>{e(k["t"])}.</strong> {e(k["p"])}</li>' for k in v['knoppen']) + '</ul>'
    bladen.append(blad('Rekenvoorbeeld' if v.get('tabel') else 'Praktijkvoorbeeld', v['kop'], vb))
    bladen.append(blad('Checklist', c['kop'], f'<p>{e(c["intro"])}</p><ul class="hb-check">' + ''.join(f'<li>{e(q)}</li>' for q in c['vragen']) +
                       f'</ul><aside class="sv-blok"><p class="sv-blok-k">Samen beantwoorden</p><p>{e(c["aanbod"])}</p></aside>'))
    bladen.append(blad('De planner', p['kop'], ''.join(f'<p>{e(x)}</p>' for x in p['p']) +
                       f'<aside class="sv-blok"><p class="sv-blok-k">Uitnodiging</p><p>{e(p["uitnodiging"])}</p></aside>'))
    return omhulsel(d, foto, kantoor, bladen)


def boek_vrij(d, foto, kantoor, blad):
    return omhulsel(d, foto, kantoor, [blad(u['kicker'], u['kop'], ''.join(blok(b) for b in u['blokken'])) for u in d['paginas']])


def omhulsel(d, foto, kantoor, bladen):
    chips = ''.join(f'<li>{e(x)}</li>' for x in d['chips'][:3])
    return f'''<div class="sv-boek hb" id="sv-boek" data-embed="brochure-{d["slug"]}-embed.html" data-titel="{e(d["titel"])}" data-naam="nvhp-{d["slug"]}-2027">
<div class="sv-lees"><select id="sv-spring" aria-label="Ga naar pagina"><option value="">Ga naar pagina…</option></select><button type="button" id="sv-modus">Doorlopend lezen</button></div>
<section class="sv-cover">
<div class="sv-cover-kop"><img class="sv-nvhp" src="assets/img/nvhp-logo-hr.png" alt="NVHP – Nederlandse Vereniging van Hypothecair Planners" width="220" height="114"><span class="sv-kantoorlogo" data-logo></span></div>
<p class="sv-kicker">{e(d["kicker"])}</p>
<h1>{e(d["titel"])}</h1>
<p class="sv-sub">{e(d["sub"])}</p>
<ul class="sv-chips">{chips}</ul>
<img class="sv-foto" src="{foto}" alt="{e(d["alt"])}" width="1600" height="1067">
<div class="sv-cover-voet"><p class="sv-payoff">Voor een hypotheek die {sv.HART}</p>{kantoor}</div>
</section>
{chr(10).join(bladen)}
<section class="sv-blad sv-slot"><p class="sv-kicker">Tot slot</p><h2>Heb je vragen?</h2><div class="sv-tekst"><p>{e(d["slot"]) if d.get("slot") else SLOT}</p></div>
{kantoor}
<blockquote class="sv-citaat hb-citaat">{e(d["citaat"])}</blockquote>
<p class="sv-disclaimer">{sv.DISCLAIMER}{(" " + e(d["disclaimer_extra"])) if d.get("disclaimer_extra") else ""}</p>
<p class="sv-versie">Versie {VERSIE} · december 2026. De genoemde bedragen en normen zijn die van 2027.</p>
<div class="sv-uitgave"><div><strong>Een uitgave van de Nederlandse Vereniging van Hypothecair Planners</strong><br>De Wel 14-16, 3871 MV Hoevelaken</div><p>…die {sv.HART}</p></div>
</section>
<nav class="sv-blader" id="sv-blader" aria-label="Bladeren"><button type="button" id="sv-vorige">&lsaquo; Vorige</button><span class="sv-teller" id="sv-teller" aria-live="polite"></span><button type="button" id="sv-volgende">Volgende &rsaquo;</button></nav>
</div>'''


def bouw():
    css = f'assets/stapvoorstap.css?v={sv._v("assets/stapvoorstap.css")}'
    js = f'assets/stapvoorstap.js?v={sv._v("assets/stapvoorstap.js")}'
    kaarten = []
    for slug, _ in BROCHURES[:1] + [('stap-voor-stap-hypotheek', '')] + BROCHURES[1:] + [(s, '') for s in EXTRA]:
        pad = os.path.join(R, 'tools/hb', slug + '.json')
        if slug == 'stap-voor-stap-hypotheek':
            kaarten.append(('stap-voor-stap.html', 'Stap voor stap uitleg over een hypotheek', 'Alles wat je wilt weten over het afsluiten van een hypotheek, in 31 onderwerpen. Achter een wachtwoord.', 'assets/img/hp/adviesgesprek.jpg', None, 40))
            continue
        if not os.path.exists(pad): continue
        d = json.load(open(pad, encoding='utf-8'))
        foto, d['alt'] = FOTO[slug]
        if 'voorbeeld' in d: d['voorbeeld']['aannames'] = d['voorbeeld']['aannames'].strip()
        if 'voorbeeld' in d and d['voorbeeld']['aannames'].lower().startswith('aannames:'): d['voorbeeld']['aannames'] = d['voorbeeld']['aannames'][9:].strip()
        if 'voorbeeld' in d and d['voorbeeld']['aannames'][-1] not in '.?': d['voorbeeld']['aannames'] += '.'
        b = boek(d, foto)
        n = b.count('<section class="sv-')
        zelf = f'brochure-{slug}.html'
        vervang = lambda s: (s.replace('Jouw gegevens in dit boekje', 'Jouw gegevens in deze brochure').replace('Zet het boekje', 'Zet de brochure').replace('persoonlijke boekje', 'persoonlijke brochure')
                             .replace('het ingesloten boekje', 'de ingesloten brochure').replace('stap-voor-stap-embed.html', f'brochure-{slug}-embed.html'))
        omslag = ('<div class="sv-rij"><label class="btn-n sv-up">Eigen omslagfoto<input id="sv-omslag" type="file" accept="image/png,image/jpeg,image/webp" class="sr"></label>'
                  '<button type="button" class="btn-l" id="sv-omslag-weg">Standaardfoto terugzetten</button></div>'
                  '<p class="sv-noot-k">Een eigen omslagfoto wordt niet bewaard en geldt alleen voor deze afdruk of PDF. Kies een liggende foto van mensen in een gewone situatie.</p>')
        profiel = vervang(sv.PROFIEL).replace('<label class="sv-check">', omslag + '<label class="sv-check">', 1)
        pdf = f'brochures/handboek/nvhp-{slug}-2027.pdf'
        pdfknop = f'<a class="btn-l" href="{pdf}" target="_blank" rel="noopener">PDF zonder kantoorgegevens</a>' if os.path.exists(os.path.join(R, pdf)) else ''
        inhoud = f'''<section class="band top"><div class="wrap">
<p class="hb-terug"><a href="brochures.html">&lsaquo; Alle brochures</a></p>
<div class="sv-balk"><p class="sv-balk-t">Online te lezen, af te drukken en als PDF te bewaren met je eigen naam en logo.</p>
<span class="hb-knoppen">{pdfknop}<button type="button" class="btn-mint" id="sv-print">Afdrukken of PDF maken</button></span></div>
{HULP}
{profiel}
{vervang(sv.WEB)}
{b}
</div></section>'''
        kop = FONTS + f'\n<link rel="stylesheet" href="{css}">'
        scripts = f'<script src="assets/profielbestand.js?v={sv._v("assets/profielbestand.js")}"></script>\n<script src="{js}"></script>'
        pagina(zelf, d['titel'], d['sub'] + ' Brochure van de NVHP volgens het handboek, met je eigen naam en logo af te drukken of als PDF te bewaren.',
               None, None, [(d['titel'], None)], inhoud, extra_kop=kop, scripts=scripts,
               og={'kicker': d['kicker'], 'titel': d['titel'], 'sub': 'Brochure met je eigen naam en logo'})
        emb = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d["titel"])}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://info.hypothecairplanner.nl/{zelf}">
<link rel="icon" href="favicon.ico" sizes="any">
{FONTS}
<link rel="stylesheet" href="{css}">
</head>
<body class="sv-embed">
<div class="sv-embed-balk"><span>{e(d["titel"])}</span><button type="button" id="sv-print">Afdrukken of PDF</button></div><p class="sv-embed-melding" id="sv-status" role="status" aria-live="polite"></p>
{b}
<script src="{js}"></script>
</body>
</html>
'''
        open(os.path.join(R, f'brochure-{slug}-embed.html'), 'w', encoding='utf-8').write(emb)
        kaarten.append((zelf, d['titel'], d['sub'], foto, pdf if pdfknop else None, n))
    lijst = ''.join(f'''<article class="hb-kaart"><a class="hb-kaart-f" href="{u}" tabindex="-1" aria-hidden="true"><img src="{f}" alt="" loading="lazy" width="660" height="440"></a>
<div class="hb-kaart-t"><h2><a href="{u}">{e(t)}</a></h2><p>{e(s)}</p><p class="hb-kaart-m">{n} pagina's · versie {VERSIE}</p>
<p class="hb-kaart-k"><a class="btn-n" href="{u}">Lezen en personaliseren</a>{f'<a class="btn-l" href="{p}" target="_blank" rel="noopener">PDF</a>' if p else ''}</p></div></article>''' for u, t, s, f, p, n in kaarten)
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Brochures met eigen naam en logo</h1>
<div class="intro-box"><p class="kicker">Brochures van de NVHP</p><p>De Nederlandse Vereniging van Hypothecair Planners heeft over een aantal thema’s digitale brochures ontwikkeld. In deze brochures wordt, ten behoeve van de consument, een bepaald thema op hoofdlijnen toegelicht. Daarbij wordt telkens ook aangegeven wat de extra waarde is die een Erkend Hypothecair Planner voor de consument bij het betreffende onderwerp kan hebben.</p></div>
<section class="card" aria-labelledby="br-geb"><h2 class="card-h" id="br-geb">Gebruik van brochures</h2>
<p>Leden van de NVHP mogen deze brochures zonder aanvullende kosten gebruiken. Het staat leden dus vrij deze brochures naar specifieke relaties te zenden of om één of meer van de brochures te plaatsen op de eigen site.</p>
<p><strong>Nieuw: maak de brochure persoonlijk.</strong> Open een brochure met de knop <em>Lezen en personaliseren</em> en vul daar je gegevens in. Je krijgt de brochure met jouw naam, logo en contactgegevens op de omslag en achterin, om af te drukken, als PDF te bewaren of op je eigen website te plaatsen. Alles gebeurt in je eigen browser: je gegevens gaan niet naar de NVHP of naar een andere partij.</p>
<p class="br-noot">*De brochures zijn met zorg samengesteld maar de NVHP aanvaardt geen aansprakelijkheid voor de inhoud of juistheid van de brochures.</p></section>
<div class="hb-grid">{lijst}</div>
</div></section>'''
    scripts = ''
    hb_pdf = f'brochures/handboek-nvhp-brochures-{sv.pdfcode()}.pdf'
    hb_inhoud, hb_scripts = sv.beveilig('<section class="band top"><div class="wrap"><h1 class="pag-h1">Handboek NVHP-brochures</h1>'
        '<div class="intro-box"><p class="kicker">Versie 1.0 · december 2026</p><p>Het handboek beschrijft de eisen aan inhoud, compliance en verwijzingen voor elke consumentenbrochure van de NVHP, en het stijlboek voor vormgeving en taal.</p></div>'
        f'<p><a class="btn-n" href="{hb_pdf}" target="_blank" rel="noopener">Open het handboek (PDF)</a> <a class="btn-l" href="brochures.html">Naar de brochures</a></p></div></section>')
    pagina('handboek-nvhp-brochures.html', 'Handboek NVHP-brochures', 'Het Handboek NVHP-brochures: eisen aan inhoud, compliance en verwijzingen, en het stijlboek voor vormgeving en taal.',
           None, None, [('Handboek NVHP-brochures', None)], hb_inhoud, scripts=hb_scripts, og={'kicker': 'Handboek', 'titel': 'Handboek NVHP-brochures'})
    pagina('brochures.html', 'Brochures met eigen naam en logo', 'De NVHP-brochures voor je klanten: online te lezen, af te drukken of als PDF te bewaren met je eigen naam, logo en contactgegevens.',
           'Materialen', 'Brochures met eigen naam en logo', [('Materialen', 'materialen.html'), ('Brochures met eigen naam en logo', None)], inhoud, scripts=scripts,
           og={'kicker': 'Brochures', 'titel': 'NVHP-brochures met jouw naam en logo', 'sub': f'{len(kaarten)} brochures met je eigen naam en logo'})
    open(os.path.join(R, 'brochures-handboek.html'), 'w', encoding='utf-8').write('<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=brochures.html"><link rel="canonical" href="https://info.hypothecairplanner.nl/brochures.html"><meta name="robots" content="noindex"><title>Brochures met eigen naam en logo</title><link rel="icon" href="/favicon.ico" sizes="any"></head><body><a href="brochures.html">Naar Brochures met eigen naam en logo</a></body></html>\n')
