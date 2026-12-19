"""Startpagina van info.hypothecairplanner.nl: overzicht van alle eigen onderdelen."""
import datetime as dt, json, os, re
from bouw import pagina, e, R, SITE, N

MAANDEN = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']
CHEV = '<svg class="chev" width="8" height="14" viewBox="0 0 8 14" aria-hidden="true"><path d="M1 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'

TEGELS = [
    ('Consumenten marketing met eigen naam en logo', 'consumenten-marketing.html', 'Kant-en-klare berichten en afbeeldingen bij de NVHP-brochures en -thema’s. Vul één keer je gegevens in en deel direct via WhatsApp, e-mail, LinkedIn, Facebook of Instagram.', 'Berichten maken'),
    ('Brochures met eigen naam en logo', 'brochures.html', 'De NVHP-brochures voor je klanten over onder meer aflossen, scheiden, schenken en funderingsrisico. Download het origineel of maak een persoonlijke PDF met je naam, logo, foto en contactgegevens.', 'Naar de brochures'),
    ('Marketingstudio', 'marketingstudio.html', 'Maak een LinkedIn-carrousel, story, flyer met QR-code, e-mailbanner, nieuwsbriefblok, videoscript, klantbrieven, checklists en een reviewkaartje, allemaal met je eigen naam en logo. Plus een jaarplanner, rekenhulp en je eigen online pagina.', 'Naar de studio'),
    ('Masterclasses', 'masterclasses.html', 'Agenda en aanbod van de NVHP-masterclasses: PE-punten, docenten, locaties en prijzen. Dagelijks bijgewerkt en ook toegankelijk voor adviseurs die (nog) geen lid zijn.', 'Bekijk de agenda'),
    ('Branchenieuws', 'branchenieuws.html', 'Wekelijks de belangrijkste ontwikkelingen voor hypotheekadviseurs: wet- en regelgeving, toezicht, Kifid, NHG en de woningmarkt, kort samengevat.', 'Lees het nieuws'),
    ('Materialen', 'materialen.html', 'Alle materialen die de NVHP voor haar leden beschikbaar stelt op één plek: brochures, promotiematerialen, logo’s, de Marketing Generator en de wettenbundel.', 'Alle materialen'),
]


def nieuws(n=3):
    try:
        a = json.load(open(os.path.join(R, 'nieuws/artikelen.json'), encoding='utf-8'))['artikelen']
    except Exception:
        return ''
    a = sorted(a, key=lambda x: (x.get('datum', ''), -x.get('volgorde', 0)), reverse=True)[:n]
    li = []
    for x in a:
        d = dt.date.fromisoformat(x['datum'])
        lead = re.sub(r'<[^>]+>', '', x.get('lead', ''))
        lead = lead if len(lead) < 170 else lead[:165].rsplit(' ', 1)[0] + '…'
        li.append(f'<li><p class="hm-meta">{e(x.get("categorie", ""))} · <time datetime="{d.isoformat()}">{d.day} {MAANDEN[d.month-1]} {d.year}</time></p>'
                  f'<h3><a href="nieuws-{e(x["slug"])}.html">{e(x["titel"])}</a></h3><p>{e(lead)}</p></li>')
    return ''.join(li)


def bouw():
    tegels = ''.join(f'<article class="mat-tegel hm-tegel"><h2><a href="{u}">{e(n)}</a></h2><p>{e(t)}</p>'
                     f'<a class="btn-mint" href="{u}" tabindex="-1" aria-hidden="true">{e(k)}{CHEV}</a></article>' for n, u, t, k in TEGELS)
    nw = nieuws()
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Marketing voor de Hypothecair Planner</h1>
<div class="intro-box"><p class="kicker">info.hypothecairplanner.nl</p>
<p>Praktische hulpmiddelen van de Nederlandse Vereniging van Hypothecair Planners: materialen om met je klanten te delen, persoonlijke brochures, de agenda van de masterclasses en het laatste nieuws uit de branche.</p>
<p>Alles werkt in je browser. Je gegevens blijven op je eigen apparaat.</p></div>
<div class="mat-grid hm-grid">{tegels}</div>
{f'<h2 class="sec-title hm-kop">Laatste nieuws</h2><ul class="hm-nieuws">{nw}</ul><p><a class="btn-mint" href="branchenieuws.html">Al het branchenieuws{CHEV}</a></p>' if nw else ''}
</div></section>'''
    extra = '''<style>
.hm-tegel h2 a{color:inherit;text-decoration:none}.hm-tegel h2 a::after{content:"";position:absolute;inset:0}.hm-tegel{position:relative}
.hm-tegel:hover{box-shadow:0 4px 16px rgba(35,71,101,.15)}.hm-tegel .btn-mint{margin-top:auto}
.hm-kop{margin-top:34px}.hm-nieuws{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))}
.hm-nieuws li{background:#fff;border:1px solid var(--line,#dde5ea);border-top:3px solid var(--mint);border-radius:4px;padding:16px 18px}
.hm-nieuws h3{font:700 16px/1.35 var(--body);margin:4px 0 6px}.hm-nieuws h3 a{color:var(--navy);text-decoration:none}.hm-nieuws h3 a:hover{text-decoration:underline}
.hm-nieuws p{margin:0;font-size:14px}.hm-meta{font-size:12px!important;color:#5a6d7c;text-transform:uppercase;letter-spacing:.04em}
.intro-box p+p{margin-top:10px}
</style>
'''
    pagina('index.html', 'Marketing voor de Hypothecair Planner',
           'Consumentenmarketing, persoonlijke brochures, de masterclassagenda en het laatste nieuws voor hypotheekadviseurs, van de Nederlandse Vereniging van Hypothecair Planners.',
           'Home', None, [], inhoud, extra_kop=extra,
           og={'kicker': 'NVHP', 'titel': 'Marketing voor de Hypothecair Planner', 'sub': 'Consumentenmarketing · Brochures · Marketingstudio · Masterclasses · Branchenieuws', 'naam': 'home'})
