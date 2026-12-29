#!/usr/bin/env python3
"""info.hypothecairplanner.nl – gedeelde header, menu en footer.

Gebruik:  python3 tools/bouw.py
- vervangt de header en het kruimelpad in alle pagina's die tussen <!--kop--> en <!--/kop--> staan
- bouwt brochures.html en materialen.html uit de inhoud in tools/
"""
import html, os, re, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = 'https://www.hypothecairplanner.nl'
SITE = 'https://info.hypothecairplanner.nl/'

# (naam, url, submenu)  – eigen pagina's als relatieve url
# Alleen pagina's die op info.hypothecairplanner.nl zelf staan
UITLEG_PB = 'Je gegevens staan alleen in deze browser, niet op een server van de NVHP. Dat is goed voor je privacy, maar ze zijn weg als je je browsergeschiedenis of cookies wist, een privévenster gebruikt of op een andere computer of telefoon werkt. Download daarom een bestand met je gegevens, logo en foto. Daarmee zet je alles in één keer terug of over naar een ander apparaat, en kunnen collega’s op kantoor starten met dezelfde kantoorgegevens en hetzelfde logo. Bewaar het bestand op een veilige plek: er staan je contactgegevens in. Het werkt op alle pagina’s met je gegevens: Brochures, Consumenten marketing en Marketingstudio.'

MENU = [
    ('Home', './', []),
    ('Consumenten marketing met eigen naam en logo', 'consumenten-marketing.html', []),
    ('Brochures met eigen naam en logo', 'brochures.html', []),
    ('Marketingstudio', 'marketingstudio.html', []),
    ('Materialen', 'materialen.html', []),
    ('Branchenieuws', 'branchenieuws.html', []),
]

ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">')
OG = []  # deelafbeeldingen, verwerkt door tools/og.js

def e(s): return html.escape(s, quote=True)

def url(u, pre):
    return u if u.startswith('http') else (pre + u if u != './' else (pre or './'))

def header(actief, sub=None, pre=''):
    li = []
    for naam, u, kids in MENU:
        a = ' class="active" aria-current="page"' if naam == (sub or actief) else ''
        if kids:
            s = ''.join('<li><a href="%s"%s>%s</a></li>' % (e(url(ku, pre)), ' class="active" aria-current="page"' if (naam == actief and kn == sub) else '', e(kn)) for kn, ku in kids)
            li.append('<li class="has-sub"><a href="%s"%s>%s</a><ul class="sub" aria-label="%s">%s</ul></li>' % (e(url(u, pre)), a, e(naam), e(naam), s))
        else:
            ico = '<svg class="hm-ico" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11.5 12 4l9 7.5M5.5 10v10h5v-6h3v6h5V10" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>' if naam == 'Home' else ''
            li.append('<li><a href="%s"%s>%s%s</a></li>' % (e(url(u, pre)), a, ico, e(naam)))
    hier = next((naam for naam, u, kids in MENU if naam == (sub or actief)), '')
    return f'''<header class="site-head">
  <div class="head-in">
    <a class="logo" href="{pre or './'}" aria-label="NVHP – startpagina info.hypothecairplanner.nl"><img src="{pre}assets/img/nvhp-logo.png?v=2" alt="NVHP – Nederlandse Vereniging van Hypothecair Planners. Voor een hypotheek die klopt" width="1280" height="857"></a>
    <div class="head-r">
      <div class="terug-nav"><a class="btn-terug" href="{N}/adviseur"><svg width="8" height="14" viewBox="0 0 8 14" aria-hidden="true"><path d="M7 1L1 7l6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>Terug naar Hypothecairplanner.nl</a></div>
    </div>
  </div>
  <nav class="info-nav" id="info-nav" aria-label="Hoofdmenu">
    <button type="button" class="nav-knop" aria-expanded="false" aria-controls="hoofdmenu"><span class="nav-burger" aria-hidden="true"><i></i><i></i><i></i></span><span class="nav-lbl">Menu</span>{f'<span class="nav-hier">{e(hier)}</span>' if hier else ''}</button>
    <ul id="hoofdmenu">{''.join(li)}</ul>
  </nav>
  <script>(function(){{var n=document.getElementById('info-nav'),k=n.querySelector('.nav-knop');n.classList.add('dicht');k.addEventListener('click',function(){{var o=n.classList.toggle('open');k.setAttribute('aria-expanded',o)}});document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&n.classList.contains('open')){{n.classList.remove('open');k.setAttribute('aria-expanded','false');k.focus()}}}})}})();</script>
</header>'''

def crumbs(items, pre=''):
    """items: [(naam, url|None)] na Home / Adviseur"""
    k = [('Home', N + '/'), ('Adviseur', N + '/adviseur')] + items
    out = []
    for i, (n, u) in enumerate(k):
        out.append('<span>%s</span>' % e(n) if not u or i == len(k) - 1 else '<a href="%s">%s</a>' % (e(url(u, pre)), e(n)))
    return '<nav class="crumbs" aria-label="Kruimelpad"><div class="crumbs-in">' + '<span class="sep">/</span>'.join(out) + '</div></nav>'

def kop(actief, sub, items, pre=''):
    return '<!--kop-->\n' + header(actief, sub, pre) + '\n<!--/kop-->'

def footer(pre=''):
    f = open(os.path.join(R, 'tools/footer.html'), encoding='utf-8').read()
    try:  # drie nieuwste berichten uit het branchenieuws
        arts = json.load(open(os.path.join(R, 'nieuws/artikelen.json'), encoding='utf-8'))['artikelen']
        arts = sorted(arts, key=lambda x: (x.get('datum', ''), -x.get('volgorde', 0)), reverse=True)[:3]
        nw = ''.join(f'<li><a href="nieuws-{e(a["slug"])}.html">{e(a["titel"])}</a></li>' for a in arts)
    except Exception:
        nw = ''
    try:  # drie eerstvolgende masterclasses met nog plaats
        import datetime as dt
        from masterclasses import slug as mslug, MAANDEN as MND
        d = json.load(open(os.path.join(R, 'masterclasses/data.json'), encoding='utf-8'))
        vandaag = dt.date.today()
        ses = sorted((dt.datetime.strptime(r['datum'], '%d-%m-%Y').date(), r['begin'], c['titel'], r['locatie'])
                     for c in d['cursussen'] if c.get('titel') for r in c.get('rijen', []) if r.get('plaatsen', 0) > 0)
        ses = [s for s in ses if s[0] >= vandaag][:3]
        mc = ''.join(f'<li><a href="masterclasses.html#{mslug(t)}"><span class="foot-dat">{x.day} {MND[x.month-1][:3]}</span> {e(t)}</a><span class="foot-loc">{e(l)}</span></li>' for x, b_, t, l in ses)
    except Exception:
        mc = ''
    f = f.replace('{{MASTERCLASSES}}', mc).replace('href="masterclasses.html', 'href="' + pre + 'masterclasses.html')
    try:  # drie nieuwste onderwerpen uit Consumenten Marketing
        t = open(os.path.join(R, 'consumenten-marketing.html'), encoding='utf-8').read()
        items = json.loads(re.search(r'<script id="mk-data" type="application/json">(.*?)</script>', t, re.S).group(1))[:3]
        cm = ''.join(f'<li><a href="consumenten-marketing.html#{e(x["s"])}">{e(x["t"])}</a></li>' for x in items)
    except Exception:
        cm = ''
    f = f.replace('{{CM}}', cm).replace('href="consumenten-marketing.html', 'href="' + pre + 'consumenten-marketing.html')
    f = f.replace('{{NIEUWS}}', nw).replace('href="branchenieuws.html', 'href="' + pre + 'branchenieuws.html').replace('href="nieuws-', 'href="' + pre + 'nieuws-')
    return f.replace('src="assets/', 'src="' + pre + 'assets/')

def profielbestand_html(p):
    """Blok 'Je gegevens als bestand' (download/upload), p = voorvoegsel van de id's."""
    return (f'<div class="pb-blok"><h3>Je gegevens als bestand</h3><p>{UITLEG_PB}</p><div class="pb-knoppen">'
            f'<button type="button" class="btn-n" id="{p}-pb-down">Gegevens downloaden</button>'
            f'<label class="btn-l pb-up">Gegevens uploaden<input id="{p}-pb-up" type="file" accept=".json,application/json" class="sr"></label></div></div>')


def pagina(pad, titel, oms, actief, sub, items, inhoud, extra_kop='', scripts='', pre='', og=None):
    canon = SITE + ('' if pad == 'index.html' else pad)
    og = dict(og or {'kicker': 'NVHP', 'titel': titel})
    og.setdefault('naam', re.sub(r'\.html$', '', pad).replace('/', '-'))
    OG.append(og)
    img = SITE + 'assets/img/og/' + og['naam'] + '.jpg'
    if 'application/ld+json' not in extra_kop:  # standaard gestructureerde data voor zoekmachines en AI-zoekdiensten
        bc = [('Home', N + '/'), ('Adviseur', N + '/adviseur')] + [(n, u if (u or '').startswith('http') else SITE + (u or pad)) for n, u in items]
        ld = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'Organization', '@id': SITE + '#nvhp', 'name': 'Nederlandse Vereniging van Hypothecair Planners', 'alternateName': 'NVHP', 'url': N + '/', 'logo': SITE + 'assets/img/icon-512.png'},
            {'@type': 'WebPage', '@id': canon, 'url': canon, 'name': titel, 'description': oms, 'inLanguage': 'nl', 'publisher': {'@id': SITE + '#nvhp'}, 'image': img}]}
        extra_kop = '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n' + extra_kop
    s = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)} | NVHP</title>
<meta name="description" content="{e(oms)}">
{ICONS}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@500;700&family=Ruda:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css?v=20261217mq">
<link rel="stylesheet" href="{pre}assets/info.css?v=33">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#234765">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NVHP">
<meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(oms)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(titel)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titel)}">
<meta name="twitter:description" content="{e(oms)}">
<meta name="twitter:image" content="{img}">
{extra_kop}</head>
<body>
<a class="skip" href="#inhoud">Naar inhoud</a>
{kop(actief, sub, items, pre)}
<main id="inhoud">
{inhoud}
</main>
{footer(pre)}
{scripts}{banner(pre)}</body>
</html>
'''
    os.makedirs(os.path.dirname(os.path.join(R, pad)) or R, exist_ok=True)
    open(os.path.join(R, pad), 'w', encoding='utf-8').write(s)

def banner(pre=''):
    import hashlib
    f = os.path.join(R, 'assets/mc-banner-data.js')
    v = hashlib.md5(open(f, 'rb').read()).hexdigest()[:8] if os.path.exists(f) else '1'
    return f'<script src="{pre}assets/mc-banner-data.js?v={v}"></script>\n<script src="{pre}assets/mc-banner.js?v=2"></script>\n'

def sitemap():
    """sitemap.xml, robots.txt en llms.txt (vindbaarheid in zoekmachines en AI-zoekdiensten)."""
    import glob, datetime as dt, hashlib
    hf = os.path.join(R, 'tools/.sitemap.json')  # lastmod verandert alleen als de inhoud verandert
    oud = json.load(open(hf)) if os.path.exists(hf) else {}
    nieuw, urls = {}, []
    for f in sorted(glob.glob(os.path.join(R, '*.html')) + glob.glob(os.path.join(R, 'deel', '*.html'))):
        rel = os.path.relpath(f, R)
        if rel in ('marketing-materialen.html', 'nvhp-nieuws.html', 'rekenhulp.html', 'adviseur.html', 'stap-voor-stap-embed.html', 'brochure-embed.html', 'brochures-handboek.html', 'brochures-oud.html') or f.endswith('-embed.html'): continue
        t = open(f, encoding='utf-8').read()
        if 'noindex' in t[:3000]: continue
        if 'id="sv-poort"' in t: continue  # achter het wachtwoord: niet in de sitemap
        u = SITE + ('' if rel == 'index.html' else rel)
        prio = '1.0' if rel in ('index.html', 'consumenten-marketing.html', 'masterclasses.html', 'brochures.html') else ('0.5' if rel.startswith(('nieuws-', 'deel/')) else '0.8')
        h = hashlib.md5(t.encode()).hexdigest()
        lm = oud[rel][1] if rel in oud and oud[rel][0] == h else dt.date.today().isoformat()
        nieuw[rel] = [h, lm]
        urls.append(f'<url><loc>{u}</loc><lastmod>{lm}</lastmod><priority>{prio}</priority></url>')
    open(os.path.join(R, 'sitemap.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n')
    json.dump(nieuw, open(hf, 'w'), indent=0, sort_keys=True)
    open(os.path.join(R, 'robots.txt'), 'w', encoding='utf-8').write('# Alle zoekmachines en AI-zoekdiensten zijn welkom\nUser-agent: *\nAllow: /\n\nSitemap: ' + SITE + 'sitemap.xml\n')
    open(os.path.join(R, 'llms.txt'), 'w', encoding='utf-8').write(f'''# info.hypothecairplanner.nl

> Materialen en informatie van de Nederlandse Vereniging van Hypothecair Planners (NVHP) voor hypotheekadviseurs en financieel planners.

## Pagina's
- [Masterclasses]({SITE}masterclasses.html): agenda, aanbod, docenten en veelgestelde vragen over de NVHP-masterclasses (permanente educatie, ook voor niet-leden).
- [Brochures met eigen naam en logo]({SITE}brochures.html): NVHP-brochures voor consumenten, te personaliseren met gegevens van de adviseur.
- [Startpagina]({SITE}): overzicht van alle materialen en informatie.
- [Consumenten marketing met eigen naam en logo]({SITE}consumenten-marketing.html): kant-en-klare berichten en afbeeldingen om te delen met klanten.
- [Materialen]({SITE}materialen.html): overzicht van materialen voor leden.
- [Branchenieuws]({SITE}branchenieuws.html): wekelijks actueel nieuws uit de branche voor hypotheekadviseurs.

## Over
- Hoofdsite: {N}/
- Inschrijven voor masterclasses: https://mc.hypothecairplanner.nl/
''')
    return len(urls)

def vervang_kop(pad, actief, sub, items, pre=''):
    p = os.path.join(R, pad); t = open(p, encoding='utf-8').read()
    nieuw = kop(actief, sub, items, pre)
    if '<!--kop-->' in t:
        t = re.sub(r'<!--kop-->.*?<!--/kop-->', lambda m: nieuw, t, flags=re.S)
    else:
        t = re.sub(r'<header class="site-head">.*?</header>\n<nav class="crumbs".*?</nav>', lambda m: nieuw, t, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(t)

if __name__ == '__main__':
    import importlib.util, sys
    sys.path.insert(0, os.path.join(R, 'tools'))
    vervang_kop('consumenten-marketing.html', 'Materialen', 'Consumenten marketing met eigen naam en logo', [('Materialen', 'materialen.html'), ('Consumenten marketing met eigen naam en logo', None)])
    for mod in ('masterclasses', 'brochures', 'materialen', 'nieuws', 'studio', 'partners', 'stapvoorstap', 'hb', 'payoff', 'home'):
        if os.path.exists(os.path.join(R, 'tools', mod + '.py')):
            importlib.import_module(mod).bouw()
    # favicon-links in de handgemaakte pagina's (Consumenten Marketing, deelpagina's)
    import glob
    for f in ['consumenten-marketing.html', 'marketing-materialen.html'] + glob.glob(os.path.join(R, 'deel', '*.html')):
        p = os.path.join(R, f); s = open(p, encoding='utf-8').read()
        s2 = s.replace('<link rel="icon" href="https://www.hypothecairplanner.nl/favicon.ico">', ICONS)
        if '/favicon.ico' not in s2: s2 = s2.replace('</title>', '</title>\n' + ICONS, 1)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    # masterclassbanner ook op Consumenten Marketing
    p = os.path.join(R, 'consumenten-marketing.html'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'<script src="assets/mc-banner-data\.js[^"]*"></script>\n<script src="assets/mc-banner\.js[^"]*"></script>\n', '', s)
    s = s.replace('</body>', banner() + '</body>', 1); open(p, 'w', encoding='utf-8').write(s)
    # footer van Consumenten Marketing (handgemaakte pagina) gelijk trekken
    p = os.path.join(R, 'consumenten-marketing.html'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'(?:<div class="deelbalk-wrap".*?</script>\s*)?(?:<div class="slogan-wrap">.*?</div></div></div>\s*)?<footer class="site-foot">.*?</footer>', lambda m: footer().strip(), s, count=1, flags=re.S); open(p, 'w', encoding='utf-8').write(s)
    print('sitemap.xml:', sitemap(), "url's")
    import bouw as _b  # de modules gebruiken deze instantie
    json.dump(_b.OG, open(os.path.join(R, 'tools/og.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import subprocess
    subprocess.run(['node', os.path.join(R, 'tools/og.js')], check=True)
