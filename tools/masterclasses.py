"""Masterclasses-pagina voor info.hypothecairplanner.nl.

Data: masterclasses/data.json (kopie van de agenda op mc.hypothecairplanner.nl).
Alle teksten op deze pagina zijn eigen redactie (niet gelijk aan finrecht.nl), met
schema.org-data (Course, CourseInstance, FAQPage, BreadcrumbList) voor zoekmachines
en AI-zoekdiensten. Schrijft ook assets/mc-banner-data.js voor de banner.
"""
import datetime as dt, json, os, re, urllib.parse
from bouw import pagina, e, R, SITE, N

PORTAAL = 'https://mc.hypothecairplanner.nl/'
MAANDEN = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']
DAGEN = ['maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag']

def slug(s):
    s = s.lower()
    for a, b in (('é', 'e'), ('ë', 'e'), ('ï', 'i'), ('ö', 'o'), ('ü', 'u')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

# Eigen korte omschrijving per masterclass (sleutel: begin van de slug van de titel)
OMS = {
    '3-daagse-leergang': 'Leergang van drie dagen over de juridische, financiële en fiscale kant van samenwonen, trouwen en uit elkaar gaan. Met e-learnings, toolkits en drie bijeenkomsten; wie alles afrondt, ontvangt het certificaat Financieel Relatie Adviseur.',
    'actualiteiten': 'Een halve dag bijpraten over wat er verandert in wonen, fiscaliteit en financiering – zoals het aftrektarief, de afbouw van de Wet Hillen en de startersvrijstelling – en wat dat betekent voor lopende en nieuwe adviezen.',
    'adviseren-op-basis-van-nbi': 'Verder kijken dan de maximale hypotheek: met het netto besteedbaar inkomen onderbouw je of de woonlasten ook passen bij inkomensdaling, pensioen of tegenslag.',
    'ai-basis': 'Een praktische start met ChatGPT en Copilot in de adviespraktijk: wat werkt al, waar zitten de risico’s en hoe zet je AI verantwoord in.',
    'ai-gespreksverslagen': 'Laat AI adviesgesprekken vastleggen, ordenen en samenvatten. Je dossier wordt vollediger en je bent minder tijd kwijt aan notuleren.',
    'ai-onderhoud': 'Gebruik AI om opvolgmomenten te plannen, klantdossiers actueel te houden en klanten na het passeren uit jezelf te informeren.',
    'alles-wat-je-moet-weten-over-de-wettelijke': 'De meeste Nederlanders hebben geen testament. Wat betekent de wettelijke verdeling dan voor de langstlevende, de kinderen en de hypotheek, en waar let je op in je advies?',
    'beleggen-voor': 'Fondsen, ETF’s en beleggingsportefeuilles tellen steeds vaker mee in de financiële positie van klanten. Je leert ze plaatsen in het hypotheekadvies: aflossen, aanhouden of inzetten.',
    'de-kracht-van-aandacht': 'Over communicatie en adviesvaardigheid: hoe rust, aandacht en goed luisteren vertrouwen opbouwen – en waarom klanten dat langer onthouden dan de uitleg zelf.',
    'de-nieuwe-pensioenwet': 'Wat de nieuwe pensioenwet betekent voor het pensioeninkomen van klanten, en hoe je pensioen op tijd meeneemt in de hypothecaire planning.',
    'draagplicht': 'In een halve dag de mogelijkheden en grenzen van de draagplichtovereenkomst: wanneer zet je hem in, wat leg je vast en hoe leg je het de klant uit.',
    'estate-planning-in-box-3': 'Familiehypotheek, schenken en teruglenen, vruchtgebruik: veel bestaande constructies voor vermogensoverdracht staan onder druk door de nieuwe box 3. Wat houd je aan en wat herzie je?',
    'financiele-psychologie': 'Naast rekenmodellen en fiscale kennis: inzicht in hoe klanten financiële beslissingen nemen, en hoe je daar in het adviesgesprek op inspeelt.',
    'financiering-buiten': 'Een afwijzing van de bank betekent niet automatisch dat een lening onverantwoord is. Wanneer is financiering buiten de gedragscode mogelijk, en hoe onderbouw je dat?',
    'hoe-zeker-is-de-langstlevende': 'Wat houdt een klant écht over als de partner overlijdt? Je brengt de positie van de langstlevende in kaart: woonlasten, nabestaandenpensioen, overlijdensrisicoverzekering en nalatenschap.',
    'hypotheekmaster': 'Verdieping in de fiscale behandeling van de eigen woning: nieuwe jurisprudentie, standpunten van de kennisgroepen van de Belastingdienst en de gevolgen van scheiden en verhuizen.',
    'hypotheken-en-vermogen': 'De stand van box 3 na de recente wetgeving en rechtspraak, en wat dat betekent voor de keuze tussen aflossen, sparen en beleggen naast de hypotheek.',
    'inkomensbepaling-zelfstandige': 'Winst is nog geen toetsinkomen. Je leert hoe een inkomensverklaring voor ondernemers tot stand komt en welke correcties – privé-opnames, eenmalige posten, investeringen – meetellen.',
    'intervisie': 'Pilot waarin leden in drie bijeenkomsten casussen en ervaringen uitwisselen, zodat praktijkkennis binnen de vereniging wordt gedeeld.',
    'inventariseren-fiscaal-verleden': 'Hoe breng je het eigenwoningverleden van een klant volledig in kaart – eigenwoningreserve, bestaande leningen, overgangsrecht – en welke keuzes en valkuilen volgen daaruit?',
    'kan-de-klant-na-overlijden': 'Tweetrapsmakingen, vruchtgebruik en vorderingen van kinderen: hoe een testament doorwerkt in de hypotheek, en hoe je toetst of de langstlevende in de woning kan blijven.',
    'klimaatrisico': 'Droogte, bodemdaling, funderingsschade en overstromingen raken de woningwaarde en de financierbaarheid. Zo neem je klimaatrisico’s professioneel mee in je advies.',
    'leidraad-afm': 'Advieskwaliteit op het niveau dat de AFM verwacht: de Leidraad Hypotheekadvisering en recent AFM-onderzoek vertaald naar je adviesproces en dossier.',
    'leidraad': 'De vernieuwde Leidraad Hypotheekadvisering van de AFM: wat is er veranderd, welke thema’s zijn verplicht en wat betekent dat voor je adviesrapport?',
    'overwaarde-slim': 'Ouders met een (bijna) hypotheekvrije woning die hun kinderen nu willen helpen: zo zet je overwaarde verantwoord in, zonder dat de ouders later klem komen te zitten.',
    'samengestelde-gezinnen': 'Kinderen uit eerdere relaties, ongelijke vermogens en een gezamenlijke woning: de juridische, fiscale en financiële aandachtspunten bij samengestelde gezinnen.',
    'schrijf-een-adviesrapport': 'Van analyse naar een adviesrapport dat klanten begrijpen en ook echt lezen: opbouw, taalgebruik en onderbouwing van het hypothecair plan.',
    'senioren-en-overwaarde': 'Financieringsmogelijkheden voor senioren met overwaarde in de woning – van verzilverhypotheek tot verhuizen – en de risico’s die je daarbij bespreekt.',
    'zelfstandig-wonen': 'Klanten zonder partner als financieel vangnet: zo beoordeel je of de hypotheek betaalbaar blijft bij pensioen, inkomensverlies of arbeidsongeschiktheid.',
}

# Eigen korte docentprofielen (sleutel: achternaam)
DOC = {
    'timmermans': ('Rob Timmermans', 'Directeur Impact Groep', 'Master in financial planning met meer dan dertig jaar ervaring in de branche. Staat bekend om de manier waarop hij ingewikkelde fiscale regels terugbrengt tot wat je morgen in je advies kunt gebruiken.'),
    'londema': ('Monique Londema', 'Trainer en opleider', 'Specialist in hypothecaire en totale financiële planning. Geeft de meeste NVHP-masterclasses, van betaalbaarheid en nalatenschap tot beleggen en de alleenstaande klant, en doceert in de Leergang Hypothecair Planner.'),
    'gunneman': ('Reinier Gunneman', 'Financieel adviseur en AI-trainer', 'NVHP-lid en actief adviseur in hypotheken en echtscheidingen. Leert collega’s hoe ze AI veilig en tijdbesparend inzetten in hun dagelijkse adviespraktijk.'),
    'horsthuis': ('Jasper Horsthuis', 'De Scheidingsdeskundige', 'Register Erkend Scheidingsadviseur en Erfrechtadviseur. Brengt kennis van scheiden en erfrecht samen in praktische masterclasses voor hypotheekadviseurs.'),
    'kilkens': ('Jan Kilkens', 'Trainer bij Steyn en Allberg', 'Trainer met een achtergrond in de financiële dienstverlening. Richt zich op advieskwaliteit: klantgesprek, AFM-normen en maatwerk buiten de gedragscode.'),
    'paalman': ('Frank Paalman', 'Docent bij Impact', 'Docent op het snijvlak van pensioen, vermogen en wonen: de nieuwe pensioenwet, box 3 en de mogelijkheden voor senioren met overwaarde.'),
    'pothoven': ('Eric Pothoven', 'Fiscaal trainer bij Lindenhaeghe', 'Adviseur en fiscaal trainer, gespecialiseerd in de eigenwoningregeling en de draagplichtovereenkomst. Combineert lesgeven met eigen adviespraktijk.'),
    'korrel': ('Jasper Korrel', 'Zakelijk Inkomen', 'Specialist in het bepalen van het toetsinkomen van zelfstandig ondernemers voor de hypotheekaanvraag.'),
    'glebbeek': ('Martine Glebbeek', 'De Erfenisdeskundige', 'RegisterExecuteur die klanten begeleidt bij het voorbereiden en afwikkelen van nalatenschappen.'),
    'houdt': ('Harry van Houdt', 'Nederlandse Planners Associatie', 'Financieel planner met als specialismen scheiding, pensioen, vermogens- en nalatenschapsplanning.'),
    'kuiper': ('René Kuiper', 'Kuiper act – advies, coaching en training', 'FFP CFP® met een lange loopbaan als adviseur. Traint nu vooral, onder meer in de Leergang Hypothecair Planner, en is regelmatig spreker op congressen en webinars.'),
}

def oms(c):
    s = slug(c['titel'])
    for k in sorted(OMS, key=len, reverse=True):
        if s.startswith(k):
            return OMS[k]
    return 'Zie het opleidingsportaal voor het programma van deze masterclass.'

def docent(c, r=None):
    n = (r or {}).get('docent') or (c['rijen'][0]['docent'] if c.get('rijen') else '')
    n = re.sub(r'\s+(Trainer en Opleider|MFP|RES)\b.*$', '', n).strip(' .')
    w = [slug(x) for x in n.split() if len(x) > 2]
    k = w[-1] if w else ''
    if k not in DOC:  # 'Harry' e.d.: zoek op voornaam
        k = next((d for d, v in DOC.items() if n and v[0].split()[0].lower() == n.split()[0].lower()), k)
    return (DOC[k][0] if k in DOC else n), (k if k in DOC else '')

def prijs(p):
    p = (p or '').replace('€', '').strip()
    if not p: return None
    p = p.replace('.', ',') if re.fullmatch(r'\d+\.\d{2}', p) else p
    return p if ',' in p else p + ',00'

def num(p):
    return float(p.replace('.', '').replace(',', '.')) if p else None

def foto(k, naam, w=56):
    f = os.path.join(R, 'assets/img/trainers', slug(DOC[k][0]) + '.jpg') if k else ''
    if f and os.path.exists(f):
        return f'<img class="mc-foto" src="assets/img/trainers/{slug(DOC[k][0])}.jpg" alt="{e(naam)}" width="{w}" height="{w}" loading="lazy">'
    ini = ''.join(x[0] for x in naam.split() if x[:1].isupper())[:2] or '?'
    return f'<span class="mc-foto mc-ini" aria-hidden="true">{e(ini)}</span>'

def bouw():
    data = json.load(open(os.path.join(R, 'masterclasses/data.json'), encoding='utf-8'))
    vandaag = dt.date.today()
    cur = sorted((c for c in data['cursussen'] if c.get('titel')), key=lambda c: c['titel'].lower())
    ses = []
    for c in cur:
        for r in c.get('rijen', []):
            d = dt.datetime.strptime(r['datum'], '%d-%m-%Y').date()
            if d >= vandaag:
                ses.append((d, r['begin'], c, r))
    ses.sort(key=lambda s: (s[0], s[1], s[2]['titel']))

    # ---- agenda per maand ----
    maanden, ld = {}, []
    for d, b, c, r in ses:
        naam, k = docent(c, r)
        p = r['plaatsen']
        st = 'vol' if p <= 0 else ('bijna' if p <= 3 else 'vrij')
        tag = {'vol': '<span class="mc-tag vol">Volgeboekt</span>', 'bijna': f'<span class="mc-tag bijna">Laatste {p} {"plek" if p == 1 else "plekken"}</span>',
               'vrij': f'<span class="mc-tag ok">{p} plekken vrij</span>'}[st]
        pr = prijs(r.get('prijs') or c.get('prijs'))
        maanden.setdefault((d.year, d.month), []).append(f'''<li class="mc-sessie{' is-vol' if st == 'vol' else ''}" data-datum="{d.isoformat()}" data-loc="{e(r['locatie'])}" data-docent="{e(naam)}" data-status="{st}">
  <div class="mc-dag"><span class="d">{d.day}</span><span class="m">{MAANDEN[d.month-1][:3]}</span></div>
  <div class="mc-info"><a class="mc-t" href="#{slug(c['titel'])}">{e(c['titel'])}</a>
    <p class="mc-meta"><time datetime="{d.isoformat()}T{r['begin']}">{DAGEN[d.weekday()]} {d.day} {MAANDEN[d.month-1]}</time> · {r['begin']}–{r['eind']} uur · {e(r['locatie'])} · {e(naam)}</p></div>
  <div class="mc-r">{tag}<span class="mc-prijs">{'€ ' + pr if pr else 'prijs op aanvraag'}</span>
    <a class="mc-btn" href="{e(c['url'])}" target="_blank" rel="noopener">{'Wachtlijst' if st == 'vol' else 'Aanmelden'}</a></div>
</li>''')
    agenda = ''.join(f'<h3 class="mc-maand">{MAANDEN[m-1].capitalize()} {j}</h3><ul class="mc-lijst">{"".join(v)}</ul>' for (j, m), v in maanden.items()) \
        or f'<p>Er staan op dit moment geen nieuwe data in de agenda. Kijk voor het actuele aanbod op het <a href="{PORTAAL}" target="_blank" rel="noopener">opleidingsportaal</a>.</p>'

    def opt(vals, alle, lab=lambda x: x):
        return f'<option value="">{alle}</option>' + ''.join(f'<option value="{e(v)}">{e(lab(v))}</option>' for v in vals)
    def dlab(iso):
        x = dt.date.fromisoformat(iso); return f'{DAGEN[x.weekday()][:2]} {x.day} {MAANDEN[x.month-1][:3]}'
    filt = f'''<form class="mc-filter" id="mc-filter" onsubmit="return false" aria-label="Agenda filteren">
  <label><span>Datum</span><select data-f="datum">{opt(sorted({s[0].isoformat() for s in ses}), 'Alle data', dlab)}</select></label>
  <label><span>Plaats</span><select data-f="loc">{opt(sorted({s[3]['locatie'] for s in ses}, key=str.lower), 'Alle plaatsen')}</select></label>
  <label><span>Docent</span><select data-f="docent">{opt(sorted({docent(s[2], s[3])[0] for s in ses}, key=str.lower), 'Alle docenten')}</select></label>
  <label><span>Plaatsen</span><select data-f="status"><option value="">Alles</option><option value="beschikbaar">Nog plaats</option><option value="vrij">Ruim plaats (4+)</option><option value="bijna">Bijna vol (1–3)</option><option value="vol">Volgeboekt</option></select></label>
  <div class="mc-f-acties"><span class="mc-f-tel" id="mc-f-tel" aria-live="polite"></span><button type="reset" class="mc-f-reset">Filters wissen</button></div>
</form>
<p class="mc-f-leeg" id="mc-f-leeg" hidden>Geen data gevonden voor deze keuze. Probeer een andere plaats of maand.</p>''' if ses else ''
    filt_js = '''<script>
(function(){var f=document.getElementById('mc-filter');if(!f)return;var sel=f.querySelectorAll('select'),rij=document.querySelectorAll('.mc-sessie'),tel=document.getElementById('mc-f-tel'),leeg=document.getElementById('mc-f-leeg');
function pas(){var w={},n=0;sel.forEach(function(s){w[s.getAttribute('data-f')]=s.value});
rij.forEach(function(r){var ok=true;for(var k in w){if(!w[k])continue;var v=r.getAttribute('data-'+k);if(k==='status'&&w[k]==='beschikbaar'){if(v==='vol')ok=false}else if(v!==w[k])ok=false}r.hidden=!ok;if(ok)n++});
document.querySelectorAll('.mc-lijst').forEach(function(u){var z=!!u.querySelector('.mc-sessie:not([hidden])');u.hidden=!z;var h=u.previousElementSibling;if(h&&h.classList.contains('mc-maand'))h.hidden=!z});
tel.textContent=n+' van '+rij.length+' data';leeg.hidden=n>0}
sel.forEach(function(s){s.addEventListener('change',pas)});f.addEventListener('reset',function(){setTimeout(pas,0)});
var q=new URLSearchParams(location.search);sel.forEach(function(s){var v=q.get(s.getAttribute('data-f'));if(v)s.value=v});pas()})();
</script>''' if ses else ''

    # ---- aanbod + schema.org Course ----
    kaarten, cursus_ld = [], []
    for c in cur:
        naam, k = docent(c)
        eigen = [s for s in ses if s[2] is c]
        pr = prijs(c.get('prijs'))
        vlg = (f'Eerstvolgende: {eigen[0][0].day} {MAANDEN[eigen[0][0].month-1]} in {e(eigen[0][3]["locatie"])}' + (f' (+{len(eigen)-1} andere data)' if len(eigen) > 1 else '')) if eigen else 'Nieuwe data volgen'
        kaarten.append(f'''<article class="card mc-kaart" id="{slug(c['titel'])}">
  <h3 class="mc-kt">{e(c['titel'])}</h3>
  <p class="mc-punten"><span>{e(c.get('pe') or '1')} PE-punt NVHP</span><span>SEH {e(c.get('seh') or '–')}</span><span>{'€ ' + pr if pr else 'prijs op aanvraag'}</span></p>
  <p class="mc-oms">{e(oms(c))}</p>
  <div class="mc-docent">{foto(k, naam) if naam else ''}<div><p class="mc-dn">{f'<a href="#docent-{k}">{e(naam)}</a>' if k else e(naam or 'Docent volgt')}</p><p class="mc-dl">Docent</p></div></div>
  <p class="mc-vlg">{vlg}</p>
  <p class="mc-act"><a class="btn-mint" href="{e(c['url'])}" target="_blank" rel="noopener">Programma en aanmelden</a></p>
</article>''')
        inst = []
        for d, b, _, r in eigen[:12]:
            rp = prijs(r.get('prijs') or c.get('prijs'))
            inst.append({'@type': 'CourseInstance', 'courseMode': 'Onsite', 'startDate': f'{d.isoformat()}T{r["begin"]}', 'endDate': f'{d.isoformat()}T{r["eind"]}',
                         'location': {'@type': 'Place', 'name': r['locatie'], 'address': {'@type': 'PostalAddress', 'addressLocality': r['locatie'], 'addressCountry': 'NL'}},
                         'instructor': {'@type': 'Person', 'name': docent(c, r)[0]},
                         **({'offers': {'@type': 'Offer', 'price': f'{num(rp):.2f}', 'priceCurrency': 'EUR', 'url': c['url'],
                                        'availability': 'https://schema.org/' + ('SoldOut' if r['plaatsen'] <= 0 else 'LimitedAvailability' if r['plaatsen'] <= 3 else 'InStock')}} if rp else {})})
        cursus_ld.append({'@type': 'Course', 'name': c['titel'], 'description': oms(c), 'url': SITE + 'masterclasses.html#' + slug(c['titel']),
                          'provider': {'@id': SITE + '#nvhp'}, 'inLanguage': 'nl', 'educationalLevel': 'Professional',
                          'audience': {'@type': 'Audience', 'audienceType': 'Hypotheekadviseurs en financieel planners'},
                          **({'offers': {'@type': 'Offer', 'category': 'Paid', 'price': f'{num(pr):.2f}', 'priceCurrency': 'EUR'}} if pr else {}),
                          **({'hasCourseInstance': inst} if inst else {})})

    # ---- docenten ----
    per = {}
    for c in cur:
        n, k = docent(c)
        if k: per.setdefault(k, []).append(c)
    dk = []
    for k in sorted(DOC, key=lambda k: DOC[k][0].split()[-1].lower()):
        naam, rol, bio = DOC[k]
        lijst = per.get(k, [])
        vol = [s for s in ses if docent(s[2], s[3])[1] == k]
        mcs = ''.join(f'<li><a href="#{slug(c["titel"])}">{e(c["titel"])}</a></li>' for c in lijst)
        vlg = (f'Volgende datum: {vol[0][0].day} {MAANDEN[vol[0][0].month-1]} in {e(vol[0][3]["locatie"])} · <a href="masterclasses.html?docent={urllib.parse.quote(naam)}#mc-filter">alle data</a>') if vol else \
              ('Nog geen nieuwe data' if lijst else 'Docent in de Leergang Hypothecair Planner')
        dk.append(f'''<article class="card mc-dk" id="docent-{k}">
  <div class="mc-dk-kop">{foto(k, naam, 84)}<div><h3>{e(naam)}</h3><p class="mc-dk-rol">{e(rol)}</p></div></div>
  <p class="mc-dk-bio">{e(bio)}</p>
  {f'<p class="mc-dk-sub">Geeft ({len(lijst)})</p><ul class="mc-dk-lijst">{mcs}</ul>' if lijst else ''}
  <p class="mc-vlg">{vlg}</p>
</article>''')

    # ---- feiten voor tekst, FAQ en GEO ----
    prijzen = sorted(x for x in (num(prijs(c.get('prijs'))) for c in cur) if x)
    plaatsen = sorted({s[3]['locatie'] for s in ses}, key=str.lower)
    fmt = lambda x: ('€ %.2f' % x).replace('.', ',')
    opg = dt.datetime.fromisoformat(data['opgehaald'].replace('Z', '+00:00')).date()
    FAQ = [
        ('Wie kan zich aanmelden voor een NVHP-masterclass?', 'Iedere hypotheekadviseur of financieel professional. Je hoeft geen NVHP-lid of Erkend Hypothecair Planner te zijn; niet-leden melden zich aan met hun eigen gegevens op het opleidingsportaal, leden loggen daar in.'),
        ('Hoeveel PE-punten levert een masterclass op?', 'Elke masterclass telt mee voor de permanente educatie van de NVHP. Bij de meeste masterclasses staan daarnaast SEH-punten vermeld; het aantal staat per masterclass in het overzicht.'),
        ('Hoeveel masterclasses moet een Erkend Hypothecair Planner volgen?', 'Wie de titel Erkend Hypothecair Planner in 2027 wil blijven voeren, volgt in 2026 minimaal drie verschillende masterclasses.'),
        ('Wat kost een masterclass?', f'De meeste masterclasses kosten tussen {fmt(prijzen[0])} en {fmt(prijzen[-1])} per dagdeel; langere leergangen zijn duurder. De actuele prijs staat bij elke masterclass.' if prijzen else 'De prijs staat bij elke masterclass op het opleidingsportaal.'),
        ('Waar worden de masterclasses gegeven?', ('In de huidige agenda op deze locaties: ' + ', '.join(plaatsen) + '. Een masterclass duurt meestal een ochtend of middag.') if plaatsen else 'Op verschillende locaties in Nederland; de locatie staat per datum in de agenda.'),
        ('Hoe meld ik me aan?', 'Kies een datum in de agenda en klik op Aanmelden. Je komt dan op het NVHP-opleidingsportaal (mc.hypothecairplanner.nl), waar je de aanmelding afrondt.'),
    ]
    faq_html = ''.join(f'<details class="card mc-faq"><summary><h3>{e(q)}</h3></summary><p>{e(a)}</p></details>' for q, a in FAQ)

    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': SITE + '#nvhp', 'name': 'Nederlandse Vereniging van Hypothecair Planners', 'alternateName': 'NVHP', 'url': N + '/', 'logo': SITE + 'assets/img/icon-512.png'},
        {'@type': 'WebPage', '@id': SITE + 'masterclasses.html', 'url': SITE + 'masterclasses.html', 'name': 'NVHP-masterclasses voor hypotheekadviseurs', 'inLanguage': 'nl',
         'dateModified': opg.isoformat(), 'publisher': {'@id': SITE + '#nvhp'},
         'breadcrumb': {'@type': 'BreadcrumbList', 'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': N + '/'},
             {'@type': 'ListItem', 'position': 2, 'name': 'Adviseur', 'item': N + '/adviseur'},
             {'@type': 'ListItem', 'position': 3, 'name': 'Kenniscentrum', 'item': N + '/adviseur/kenniscentrum'},
             {'@type': 'ListItem', 'position': 4, 'name': 'Masterclasses', 'item': SITE + 'masterclasses.html'}]}},
        {'@type': 'ItemList', 'name': 'Aanbod NVHP-masterclasses', 'numberOfItems': len(cursus_ld),
         'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': x} for i, x in enumerate(cursus_ld)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
    ]}
    extra = '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">\n<script type="application/ld+json">' + \
            json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n<style>.intro-box p+p{margin-top:10px}.mc-faq{padding:0}.mc-faq summary{cursor:pointer;padding:14px 18px;list-style:none}.mc-faq summary::-webkit-details-marker{display:none}.mc-faq summary h3{display:inline;font:700 16px/1.35 var(--body);color:var(--navy);margin:0}.mc-faq summary::after{content:"+";float:right;font-weight:700;color:var(--navy)}.mc-faq[open] summary::after{content:"–"}.mc-faq p{margin:0;padding:0 18px 16px}.mc-faq-grid{display:grid;gap:10px;margin-bottom:28px}.mc-w-l li{margin-bottom:8px}</style>\n'

    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">Masterclasses</h1>
<div class="intro-box"><p class="kicker">Bijscholing voor de adviespraktijk</p>
<p>Wet- en regelgeving rond wonen, pensioen en vermogen verandert elk jaar. In de NVHP-masterclasses werk je die kennis in een ochtend of middag bij, aan de hand van praktijkcasussen en met docenten die zelf in het vak staan.</p>
<p><strong>Open voor iedere adviseur:</strong> lidmaatschap van de NVHP is niet nodig om deel te nemen.</p>
<p class="meta">Agenda bijgewerkt op {opg.day} {MAANDEN[opg.month-1]} {opg.year} · {len(ses)} data gepland · {len(cur)} masterclasses in het aanbod</p></div>
<div class="status-bar" role="note"><p><strong>Plaatsen en data kunnen intussen veranderd zijn.</strong> De actuele beschikbaarheid zie je bij het aanmelden op het <a href="{PORTAAL}" target="_blank" rel="noopener">opleidingsportaal van de NVHP</a>.</p></div>
<div class="card"><h2 class="card-t">Agenda</h2>
{filt}{agenda}</div>
{filt_js}
<section class="mc-waarom" aria-labelledby="mc-waarom-t">
<h2 class="sec-title" id="mc-waarom-t">Wat een masterclass je oplevert</h2>
<div class="mc-grid mc-w-grid">
<div class="card mc-w"><h3 class="mc-w-t">Direct bruikbaar in je volgende adviesgesprek</h3><ul class="mc-w-l">
<li><strong>Bij met de regels.</strong> Belastingwijzigingen, leennormen, NHG-voorwaarden, box 3 en de pensioentransitie: je hoort wat er verandert en wat het voor je klanten betekent.</li>
<li><strong>Grip op lastige dossiers.</strong> Scheiding, overlijden, het fiscale verleden en aflossingsvrije leningen zijn onderwerpen waar het in de praktijk vaak misgaat. Masterclasses gaan precies daarover.</li>
<li><strong>Leren van collega’s.</strong> Je werkt in kleine groepen aan casussen en hoort hoe andere adviseurs het aanpakken.</li>
</ul></div>
<div class="card mc-w"><h3 class="mc-w-t">Punten voor je permanente educatie</h3>
<p>Elke masterclass telt mee voor de PE-verplichting van de NVHP; bij de meeste staan ook SEH-punten vermeld. Erkend Hypothecair Planners die hun titel in 2027 willen houden, volgen in 2026 ten minste drie verschillende masterclasses.</p>
<p>Nog geen Hypothecair Planner? Een masterclass is een goede manier om kennis te maken met hypothecaire planning en de <a href="{N}/adviseur/lidmaatschap">vereniging</a>.</p>
<p><a class="btn-mint" href="{PORTAAL}" target="_blank" rel="noopener">Naar het opleidingsportaal</a></p></div>
</div>
</section>
<h2 class="sec-title mc-alle" id="aanbod">Het aanbod</h2>
<div class="mc-grid">{''.join(kaarten)}</div>
<h2 class="sec-title mc-alle" id="docenten">De docenten</h2>
<p class="mc-dk-intro">Alle docenten combineren lesgeven met eigen praktijkervaring in advies, fiscaliteit of recht. De NVHP-commissie Masterclasses kiest hen per onderwerp.</p>
<div class="mc-grid mc-dk-grid">{''.join(dk)}</div>
<h2 class="sec-title mc-alle" id="vragen">Veelgestelde vragen</h2>
<div class="mc-faq-grid">{faq_html}</div>
</div></section>'''

    pagina('masterclasses.html', 'Masterclasses voor hypotheekadviseurs',
           f'Agenda en aanbod van de NVHP-masterclasses: {len(cur)} onderwerpen over hypotheek, fiscaliteit, pensioen en nalatenschap, met PE-punten. Ook voor niet-leden.',
           'Kenniscentrum', 'Masterclasses', [('Kenniscentrum', N + '/adviseur/kenniscentrum'), ('Masterclasses', None)], inhoud,
           extra_kop=extra,
           og={'kicker': 'Masterclasses', 'titel': 'NVHP-masterclasses voor hypotheekadviseurs', 'sub': f'{len(cur)} onderwerpen · PE-punten · ook voor niet-leden', 'naam': 'masterclasses'})

    ban = [{'t': c['titel'], 'd': d.isoformat(), 'b': r['begin'], 'e': r['eind'], 'l': r['locatie'], 'p': r['plaatsen'], 'u': c['url'], 'a': slug(c['titel'])}
           for d, b, c, r in ses]
    open(os.path.join(R, 'assets/mc-banner-data.js'), 'w', encoding='utf-8').write(
        'window.FR_MC=' + json.dumps(ban[:40], ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'masterclasses.html: {len(cur)} masterclasses, {len(ses)} data')
