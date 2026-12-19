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
MENU = [
    ('Kenniscentrum', N + '/adviseur/kenniscentrum', []),
    ("Thema's", N + '/adviseur/themas', []),
    ('Materialen', 'materialen.html', [
        ('Brochures', 'brochures.html'),
        ('Promotiematerialen', N + '/adviseur/materialen/promotiematerialen'),
        ('Wettenbundel', N + '/adviseur/materialen/wettenbundel'),
        ("Logo's NVHP", N + '/adviseur/materialen/logos-nvhp'),
        ('Marketing Generator', N + '/adviseur/materialen/marketing-generator'),
        ('Consumenten Marketing', './'),
    ]),
    ('Lidmaatschap', N + '/adviseur/lidmaatschap', []),
    ('Over NVHP', N + '/adviseur/over-nvhp', []),
    ('Publicaties', N + '/adviseur/publicaties', [
        ("Thema's", N + '/adviseur/themas'),
        ('Brochures', 'brochures.html'),
        ('NVHP-nieuws', 'nvhp-nieuws.html'),
        ('Nieuws voor de leden', N + '/adviseur/publicaties/nieuws'),
        ('Nieuws voor de branche', N + '/adviseur/publicaties/nieuws-branche'),
    ]),
    ('Contact', N + '/adviseur/contact', []),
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
        a = ' class="active"' if naam == actief else ''
        if kids:
            s = ''.join('<li><a href="%s"%s>%s</a></li>' % (e(url(ku, pre)), ' class="active" aria-current="page"' if (naam == actief and kn == sub) else '', e(kn)) for kn, ku in kids)
            li.append('<li class="has-sub"><a href="%s"%s>%s</a><ul class="sub" aria-label="%s">%s</ul></li>' % (e(url(u, pre)), a, e(naam), e(naam), s))
        else:
            li.append('<li><a href="%s"%s>%s</a></li>' % (e(url(u, pre)), a, e(naam)))
    return f'''<header class="site-head">
  <div class="head-in">
    <a class="logo" href="{N}/" aria-label="NVHP – Nederlandse Vereniging van Hypothecair Planners"><img src="{pre}assets/img/nvhp-logo.png" alt="NVHP – Nederlandse Vereniging van Hypothecair Planners. Voor een hypotheek die klopt" width="640" height="430"></a>
    <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Menu openen">
    <label for="navtoggle" class="burger" aria-hidden="true"><span></span><span></span><span></span></label>
    <div class="head-r">
      <div class="head-top">
        <a class="btn-mint" href="{N}/user/login?destination=/portal">Leden inlog<svg class="chev" width="8" height="14" viewBox="0 0 8 14" aria-hidden="true"><path d="M1 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>
      </div>
      <nav class="servnav" aria-label="Doelgroep"><ul><li><a href="{N}/consument">Consument</a></li><li><a class="active" href="{N}/adviseur">Adviseur</a></li><li><a href="{N}/examen-lhp">Examen LHP</a></li></ul></nav>
      <nav class="mainnav" aria-label="Hoofdmenu"><ul>{''.join(li)}</ul></nav>
    </div>
  </div>
</header>'''

def crumbs(items, pre=''):
    """items: [(naam, url|None)] na Home / Adviseur"""
    k = [('Home', N + '/'), ('Adviseur', N + '/adviseur')] + items
    out = []
    for i, (n, u) in enumerate(k):
        out.append('<span>%s</span>' % e(n) if not u or i == len(k) - 1 else '<a href="%s">%s</a>' % (e(url(u, pre)), e(n)))
    return '<nav class="crumbs" aria-label="Kruimelpad"><div class="crumbs-in">' + '<span class="sep">/</span>'.join(out) + '</div></nav>'

def kop(actief, sub, items, pre=''):
    return '<!--kop-->\n' + header(actief, sub, pre) + '\n' + crumbs(items, pre) + '\n<!--/kop-->'

def footer(pre=''):
    f = open(os.path.join(R, 'tools/footer.html'), encoding='utf-8').read()
    return f.replace('src="assets/', 'src="' + pre + 'assets/')

def pagina(pad, titel, oms, actief, sub, items, inhoud, extra_kop='', scripts='', pre='', og=None):
    canon = SITE + pad
    og = dict(og or {'kicker': 'NVHP', 'titel': titel})
    og.setdefault('naam', re.sub(r'\.html$', '', pad).replace('/', '-'))
    OG.append(og)
    img = SITE + 'assets/img/og/' + og['naam'] + '.jpg'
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
<link rel="stylesheet" href="{pre}assets/info.css?v=3">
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
{scripts}</body>
</html>
'''
    os.makedirs(os.path.dirname(os.path.join(R, pad)) or R, exist_ok=True)
    open(os.path.join(R, pad), 'w', encoding='utf-8').write(s)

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
    vervang_kop('index.html', 'Materialen', 'Consumenten Marketing', [('Materialen', 'materialen.html'), ('Consumenten Marketing', None)])
    for mod in ('brochures', 'materialen', 'nieuws'):
        if os.path.exists(os.path.join(R, 'tools', mod + '.py')):
            importlib.import_module(mod).bouw()
    # favicon-links in de handgemaakte pagina's (Consumenten Marketing, deelpagina's)
    import glob
    for f in ['index.html', 'marketing-materialen.html'] + glob.glob(os.path.join(R, 'deel', '*.html')):
        p = os.path.join(R, f); s = open(p, encoding='utf-8').read()
        s2 = s.replace('<link rel="icon" href="https://www.hypothecairplanner.nl/favicon.ico">', ICONS)
        if '/favicon.ico' not in s2: s2 = s2.replace('</title>', '</title>\n' + ICONS, 1)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    import bouw as _b  # de modules gebruiken deze instantie
    json.dump(_b.OG, open(os.path.join(R, 'tools/og.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import subprocess
    subprocess.run(['node', os.path.join(R, 'tools/og.js')], check=True)
