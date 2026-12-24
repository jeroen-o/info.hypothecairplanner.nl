"""Materialenpagina, naar hypothecairplanner.nl/adviseur/materialen."""
from bouw import pagina, e, N

TEGELS = [
    ('Brochures met eigen naam en logo', 'De NVHP heeft over een aantal thema’s digitale brochures ontwikkeld. In deze brochures wordt, ten behoeve van de consument, een bepaald thema op hoofdlijnen toegelicht. Nieuw: maak ze persoonlijk met je eigen naam, logo, foto en contactgegevens.', 'brochures.html', None),
    ('Consumenten marketing met eigen naam en logo', 'Kant-en-klare berichten en afbeeldingen bij de NVHP-brochures en -thema’s. Vul je gegevens in en deel direct via e-mail, WhatsApp, LinkedIn, Facebook of Instagram.', 'consumenten-marketing.html', None),
    ('Marketingstudio', 'LinkedIn-carrousel, story, flyer met QR-code, e-mailbanner, nieuwsbriefblok, videoscript, klantbrieven, checklists, reviewkaartje, jaarplanner, rekenhulp en je eigen online pagina: allemaal met je eigen naam en logo.', 'marketingstudio.html', None),
    ('Pay-off: voor een hypotheek die klopt', 'De pay-off en het NVHP-logo in twintig kant-en-klare formaten: vierkant en story voor social media, LinkedIn-omslag, e-mailbanner, ronde sticker, achtergrond voor je videogesprek en je telefoon, een poster en een kloppend hart.', 'pay-off.html', None),
    ('Promotiematerialen', 'Maak uw prospects en relaties direct bekend met uw meerwaarde. Via de promotiematerialen van NVHP profileert u zich moeiteloos als Erkend Hypothecair Planner.', N + '/adviseur/materialen/promotiematerialen', None),
    ('Marketing Generator', 'Maak in een paar klikken je eigen marketingmaterialen in de huisstijl van NVHP. Vul je gegevens één keer in en genereer direct een e-mailhandtekening voor Outlook, een visitekaartje, een LinkedIn-banner en een Teams-achtergrond.', N + '/adviseur/materialen/marketing-generator', None),
    ("Logo's NVHP", 'Een hypotheek is geen handtekening op één dag. Het is een verbintenis die jaren meegaat — vaak dertig. Onze pay-off vat in één woord samen waar de hypothecair planner voor staat.', N + '/adviseur/materialen/logos-nvhp', 'Voor een hypotheek die kl<span class="hart-z" aria-hidden="true">&#9829;</span><span class="sr">o</span>pt'),
    ('Wettenbundel', 'Wetgeving Financiële Dienstverlening 2027: het naslagwerk met de wet- en regelgeving per 1 januari 2027, met ledenkorting en voorinschrijving op de editie 2027.', N + '/adviseur/materialen/wettenbundel', None),
]

CHEV = '<svg class="chev" width="8" height="14" viewBox="0 0 8 14" aria-hidden="true"><path d="M1 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'

def bouw():
    t = []
    for naam, tekst, url, sub in TEGELS:
        t.append(f'<article class="mat-tegel"><h2>{e(naam)}</h2>' + (f'<p class="mat-sub">{sub}</p>' if sub else '') +
                 f'<p>{e(tekst)}</p><a class="btn-mint" href="{e(url)}">{e(naam)}{CHEV}</a></article>')
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Materialen</h1>
<p class="mat-intro">De NVHP stelt haar leden diverse materialen ter beschikking die zij kunnen inzetten in de dienstverlening aan hun relaties.</p>
<div class="mat-grid">{''.join(t)}</div>
</div></section>'''
    pagina('materialen.html', 'Materialen', 'De NVHP stelt haar leden diverse materialen ter beschikking: brochures, consumentenmarketing, promotiematerialen, logo’s en de wettenbundel.',
           'Materialen', None, [('Materialen', None)], inhoud,
           og={'kicker': 'Materialen', 'titel': 'Materialen voor de Hypothecair Planner', 'sub': 'Brochures, consumentenmarketing, promotiematerialen, logo’s en de wettenbundel'})
