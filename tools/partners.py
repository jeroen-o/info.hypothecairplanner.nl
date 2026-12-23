"""Kennispartnerschap 2027: waarom partner worden van de NVHP (bron: NVHP-Kennispartnerschap-2027.pdf)."""
from bouw import pagina, e
import stapvoorstap as sv

MAIL = 'mailto:info@hypothecairplanner.nl?subject=' + 'Kennispartnerschap%202027'

WAAROM = [
    ('Bereik de bovenste zes procent', 'Ongeveer 1.200 van de ruim 20.000 hypotheekadviseurs zijn Erkend Hypothecair Planner: hbo-opgeleid, met een lang trackrecord en een jaarlijkse bijscholingsplicht. Bij hen komen de complexe dossiers terecht.'),
    ('Geloofwaardigheid in plaats van vierkante meters', 'De NVHP verkoopt geen zichtbaarheid per vierkante meter. U levert inhoud, de vereniging borgt de kwaliteit. Dat werkt trager dan een beursvloer en het beklijft langer.'),
    ('Onafhankelijk, en daardoor overtuigend', 'De NVHP bepaalt het thema en voert de eindredactie. Inhoud die herkenbaar onafhankelijk tot stand komt, overtuigt planners beter dan een verkoopverhaal.'),
    ('Blijvend vindbaar', 'Webinars, podcasts en hackathonresultaten blijven beschikbaar in het Kenniscentrum en worden jaren later nog bekeken en beluisterd.'),
    ('Zichtbaar tot buiten de ledenkring', 'De Praktijkmonitor verschijnt als openbaar rapport met persbericht, met de partner vermeld als financier van het onderzoek.'),
    ('Schaarste boven volume', 'Per vorm geldt een maximum per jaar en per partner. Exposure die iedereen kan kopen, is geen exposure.'),
    ('U investeert in het vak', 'De NVHP heeft geen winstoogmerk. Wat overblijft, gaat naar het betaalbaar en voordeliger maken van de opleiding tot Hypothecair Planner, onder meer voor adviseurs tot en met 35 jaar.'),
    ('Direct contact met planners', 'Partnerclasses, roadshows, Jong Gehoord, de hackathon en het ALV-diner brengen u rechtstreeks in gesprek met leden, zonder dat persoonsgegevens worden gedeeld.'),
]

GROEPEN = [
    ('Kennis delen', 'Vormen waarin een partner zijn expertise rechtstreeks bij de planners brengt.', [
        ('Inhoudelijk webinar', 'per webinar', 2500, ['Live webinar van maximaal 60 minuten voor NVHP-leden', 'De partner levert de inhoudelijke expert; de NVHP levert de gespreksleider en stelt het thema in overleg vast', 'Aankondiging in de ledennieuwsbrief en op hypothecairplanner.nl', 'De opname blijft on demand beschikbaar in het Kenniscentrum', 'Maximaal zes webinars per jaar, één per partner']),
        ('Partnerclass', 'per dagdeel', 3000, ['Verdiepende sessie met planners, een dagdeel, fysiek of online', 'Kleine groep van vijftien tot twintig deelnemers', 'De partner brengt een praktijkcasus of vraagstuk in; de NVHP stelt het programma vast', 'Ruimte voor casuïstiek, discussie en rekenen aan echte dossiers', 'Maximaal vier partnerclasses per jaar']),
        ('Podcast- of videoreeks', 'per reeks', 5000, ['Reeks van vier vakgesprekken met hypothecair planners over één doorlopend thema', 'De NVHP voert de regie en de eindredactie', 'Publicatie in het Kenniscentrum, de nieuwsbrief en op de kanalen van de vereniging', 'Vermelding als reekspartner in intro en outro van elke aflevering', 'Eén reekspartner per jaar']),
        ('Inhoudelijke roadshow', 'per reeks', 4500, ['Drie regionale bijeenkomsten (noord, midden, zuid) van circa drie uur', 'Locatie bij de partner of in overleg elders', 'De partner levert spreker en praktijkcasus; de NVHP bewaakt de vakinhoud', 'Inclusief netwerkmoment met borrel of lunch', 'Geaggregeerde terugkoppeling: opkomst en inhoudelijke evaluatie']),
    ]),
    ('Het vak verder brengen', 'Partner en vereniging maken samen iets dat er nog niet is. Hier maakt het kennispartnerschap het meeste verschil, voor de leden én voor de zichtbaarheid van de partner buiten de eigen kring.', [
        ('Themapartner', 'per thema', 5000, ['Een jaar verbonden aan één NVHP-thema: duurzaamheid, aflosvrij, fundering, onderhoud en nazorg, familiehypotheek of ECB-beleid', 'De partner levert data, praktijkcijfers en expertise aan de thema-eigenaar (een lid)', 'Vermelding als kennisbijdrage op de themapagina en bij publicaties uit het thema', 'De thema-eigenaar houdt de pen; de partner levert input, geen tekst', 'Eén partner per thema per jaar']),
        ('Praktijkmonitor', 'per onderzoek', 10000, ['Jaarlijks onderzoek onder de circa 1.200 planners over één thema uit de praktijk', 'De NVHP is afzender: vraagstelling, analyse en publicatie liggen bij de vereniging', 'Openbaar rapport met persbericht, zichtbaar tot buiten de ledenkring', 'De partner wordt genoemd als financier en mag onderwerpen aandragen', 'Eén monitor per jaar']),
        ('Hackathonpartner', 'per editie', 12500, ['Eén dag waarop planners, ontwikkelaars en specialisten van de partner samen een vraagstuk uit de adviespraktijk aanpakken', 'Het resultaat is iets werkends: een rekentool, standaarddocument of slimmer adviesproces', 'Locatie bij de partner; de NVHP selecteert de leden en bewaakt het vraagstuk', 'Het resultaat komt beschikbaar voor alle leden via het Kenniscentrum', 'Maximaal één hackathon per jaar']),
        ('Jong Gehoord', 'per sessie', 2500, ['Rondetafel van circa twee uur met acht tot twaalf Young NVHP-leden tot en met 35 jaar', 'De partner legt een vraagstuk voor: product, proces, campagne of de toekomst van het vak', 'Chatham House: wat gezegd wordt mag de partner gebruiken, wie het zei blijft binnen de kamer', 'Schriftelijke terugkoppeling van de rode draad', 'Twee sessies per jaar, één per partner, en geen verkooppraatje']),
    ]),
    ('De vereniging steunen', 'Vormen zonder podium: de partner draagt bij aan wat de NVHP sowieso doet.', [
        ('Bijdrage opleiding jonge adviseurs', 'per jaar', 5000, ['Financiert korting op de Leergang Hypothecair Planner voor adviseurs tot en met 35 jaar', 'Indicatief: circa tien deelnemers krijgen € 500 korting op het cursusgeld', 'Vermelding als opleidingspartner in de communicatie rond de leergang', 'Jaarlijkse terugkoppeling over het gebruik van de regeling', 'Geen invloed op lesstof, toelating, examinering of docentkeuze']),
        ('Diner bij de Algemene Ledenvergadering', 'per jaar', 3500, ['Bijdrage aan het diner na de ALV, elk jaar in april', 'Twee plaatsen aan tafel voor vertegenwoordigers van de partner', 'De voorzitter introduceert de partner kort bij aanvang van het diner', 'Informeel contact met het bestuur en een dwarsdoorsnede van de leden', 'De partner schuift aan bij het diner, niet bij de vergadering zelf']),
    ]),
]

# eigen expert, contact met leden, blijvend vindbaar, terugkoppeling
MATRIX = [
    ('Inhoudelijk webinar', '1011'), ('Partnerclass', '1101'), ('Podcast- of videoreeks', '1011'),
    ('Inhoudelijke roadshow', '1101'), ('Themapartner', '1011'), ('Praktijkmonitor', '0011'),
    ('Hackathonpartner', '1111'), ('Jong Gehoord', '0101'), ('Bijdrage opleiding jonge adviseurs', '0001'),
    ('Diner bij de Algemene Ledenvergadering', '0100'),
]

SPELREGELS = [
    ('De bijdrage is kostendekkend, niet winstgevend.', 'De NVHP maakt geen marge. De bijdrage dekt organisatie, productie en begeleiding; wat overblijft gaat naar de opleiding tot Hypothecair Planner. De verantwoording loopt via de jaarrekening van de vereniging.'),
    ('De NVHP bepaalt het thema en voert de eindredactie.', 'Een bijdrage kan worden geweigerd of aangepast als die inhoudelijk tekortschiet of te commercieel is.'),
    ('Geen productverkoop in de inhoudelijke content.', 'Geen aanbieding, tarief of productvergelijking die op de partner zelf is toegesneden.'),
    ('Geen deelnemerslijsten.', 'Partners ontvangen nooit namen, e-mailadressen of andere persoonsgegevens. Terugkoppeling is altijd geaggregeerd.'),
    ('Bij de praktijkmonitor ligt alles bij de vereniging.', 'Geen inzage vooraf en geen publicatieveto, ook niet als de uitkomst de partner niet uitkomt.'),
    ('Een thema blijft van de leden.', 'Een partner wordt geen themapartner van een dossier dat rechtstreeks over zijn eigen beleid of producten gaat.'),
    ('Wat in een hackathon wordt gemaakt, is van de NVHP en haar leden.', 'De partner krijgt een gebruiksrecht, geen eigendom.'),
    ('Jong Gehoord is een gesprek, geen pitch.', 'De partner luistert; de leden praten. Herleidbaar tot een persoon wordt het niet.'),
    ('Commerciële uitingen worden als zodanig gelabeld.', 'Ze staan herkenbaar los van de redactionele inhoud.'),
    ('Schaarste boven volume.', 'Per vorm geldt een maximum per jaar en per partner.'),
    ('Het ALV-diner staat los van de vergadering.', 'Het formele deel, waarin de leden besluiten over bestuur, contributie en beleid, blijft van de leden.'),
    ('De opleidingsbijdrage koopt geen invloed.', 'Niet op lesstof, toelating, examinering, en niet op wie de korting krijgt.'),
]

def eur(n):
    return '€ ' + f'{n:,}'.replace(',', '.')

V = '<span class="kp-ja" aria-label="ja">&#10003;</span>'
X = '<span class="kp-nee" aria-label="nee">&mdash;</span>'

def bouw():
    waarom = ''.join(f'<div class="kp-why"><h3>{e(t)}</h3><p>{e(p)}</p></div>' for t, p in WAAROM)
    groepen, rijen = [], []
    for g, intro, vormen in GROEPEN:
        kaarten = ''.join(
            f'<article class="kp-vorm"><h3>{e(n)}</h3><ul>' + ''.join(f'<li>{e(p)}</li>' for p in pts) +
            f'</ul><p class="kp-prijs"><span>bijdrage {e(per)}</span><strong>{eur(b)}</strong></p></article>'
            for n, per, b, pts in vormen)
        groepen.append(f'<section class="kp-groep"><h2>{e(g)}</h2><p class="kp-lead">{e(intro)}</p><div class="kp-grid">{kaarten}</div></section>')
        rijen.append(f'<tr class="kp-cat"><th colspan="2" scope="colgroup">{e(g)}</th></tr>' +
                     ''.join(f'<tr><td>{e(n)}</td><td class="kp-r">{eur(b)}</td></tr>' for n, per, b, pts in vormen))
    totaal = sum(b for _, _, vs in GROEPEN for _, _, b, _ in vs)
    assert totaal == 53500, totaal
    matrix = ''.join(f'<tr><td>{e(n)}</td>' + ''.join(f'<td>{V if c == "1" else X}</td>' for c in m) + '<td>nee</td></tr>' for n, m in MATRIX)
    regels = ''.join(f'<li><strong>{e(t)}</strong> {e(p)}</li>' for t, p in SPELREGELS)
    inhoud = f'''<section class="band top"><div class="wrap kp">
<p class="kp-kicker">Kennispartnerschap 2027</p>
<h1 class="pag-h1">Kennispartner worden van de NVHP</h1>
<div class="kp-hero">
<p>Nederland telt ruim 20.000 hypotheekadviseurs. Ongeveer 1.200 van hen mogen zich <strong>Erkend Hypothecair Planner</strong> noemen: adviseurs met een afgeronde hbo-opleiding, een aantoonbaar lang trackrecord en een jaarlijkse verplichting om bij te blijven. Dat is de bovenste zes procent van de markt: de adviseurs bij wie de complexe dossiers terechtkomen.</p>
<p>Als kennispartner brengt u uw expertise rechtstreeks bij deze groep. U levert inhoud, de vereniging borgt de kwaliteit. Wat u terugkrijgt is geloofwaardigheid bij een kleine, zwaar gekwalificeerde groep die het vak serieus neemt.</p>
<p><a class="btn-mint" href="{MAIL}">Neem contact op met het secretariaat</a></p>
</div>
<div class="kp-cijfers">
<div><strong>± 1.200</strong><span>Erkend Hypothecair Planners</span></div>
<div><strong>6%</strong><span>van alle hypotheekadviseurs in Nederland</span></div>
<div><strong>10</strong><span>vormen van kennispartnerschap</span></div>
<div><strong>t/m 35 jaar</strong><span>doelgroep van de opleidingsbijdrage</span></div>
</div>

<section class="kp-groep"><h2>Waarom kennispartner worden?</h2>
<p class="kp-lead">Wat het partnerschap u als partner oplevert, en waarom het anders werkt dan een stand op een beurs.</p>
<div class="kp-whygrid">{waarom}</div></section>

{''.join(groepen)}

<section class="kp-groep"><h2>Wat een kennispartner krijgt</h2>
<p class="kp-lead">Naamsvermelding in de ledennieuwsbrief, op hypothecairplanner.nl en in het jaarbericht hoort bij elke vorm. Dit verschilt per vorm:</p>
<div class="kp-tabel"><table class="kp-matrix"><thead><tr><th scope="col">Vorm</th><th scope="col">Eigen expert</th><th scope="col">Contact met leden</th><th scope="col">Blijvend vindbaar</th><th scope="col">Terug&shy;koppeling</th><th scope="col">Deelnemers&shy;gegevens</th></tr></thead><tbody>{matrix}</tbody></table></div>
<p class="kp-noot">Terugkoppeling is altijd geaggregeerd: opkomst, inhoudelijke evaluatie en, bij de opleidingsbijdrage, het aantal deelnemers. Persoonsgegevens van leden worden nooit gedeeld.</p></section>

<section class="kp-groep"><h2>Kostenbijdragen 2027</h2>
<p class="kp-lead">De NVHP heeft geen winstoogmerk. De bedragen dekken de kosten van de activiteit; er wordt geen marge op gemaakt.</p>
<div class="kp-tabel"><table class="kp-kosten"><thead><tr><th scope="col">Vorm</th><th scope="col" class="kp-r">Kostenbijdrage</th></tr></thead><tbody>{''.join(rijen)}
<tr class="kp-tot"><td>Alle tien vormen samen</td><td class="kp-r">{eur(totaal)}</td></tr></tbody></table></div>
<h3 class="kp-h3">Meerdere activiteiten</h3>
<div class="kp-tabel"><table class="kp-kosten"><thead><tr><th scope="col">Aantal vormen</th><th scope="col">Reductie</th><th scope="col">Voorbeeld</th></tr></thead><tbody>
<tr><td>2 vormen</td><td>5%</td><td>Webinar + themapartner: € 7.125 in plaats van € 7.500</td></tr>
<tr><td>3 vormen</td><td>10%</td><td>Webinar + themapartner + partnerclass: € 9.450 in plaats van € 10.500</td></tr>
<tr><td>4 vormen of meer</td><td>15%</td><td>Roadshow + monitor + themapartner + diner: € 19.550 in plaats van € 23.000</td></tr></tbody></table></div>
<p class="kp-noot">De reductie weerspiegelt de lagere organisatiekosten per activiteit, niet een staffelkorting op een verkoopprijs. Alle bedragen zijn kostenbijdragen, exclusief 21% btw, en gelden voor kalenderjaar 2027. Reiskosten van door de partner geleverde sprekers en eventuele cateringmeerkosten bij een bijeenkomst op eigen locatie zijn niet inbegrepen. Andere vormen van samenwerking: op aanvraag.</p></section>

<section class="kp-groep kp-regels"><h2>Spelregels van het kennispartnerschap</h2>
<p class="kp-lead">Deze afspraken gelden voor elke vorm. Ze beschermen de partner net zo goed als de vereniging.</p>
<ul>{regels}</ul></section>

<section class="kp-groep"><h2>Voor kantoren waar planners werken</h2>
<p class="kp-lead">Dit aanbod staat los van het kennispartnerschap en is bedoeld voor advieskantoren met een of meer Erkend Hypothecair Planners in dienst.</p>
<article class="kp-vorm kp-breed"><h3>Badge en bedrijfsvermelding</h3><ul>
<li>De badge "Bij ons werken Erkend Hypothecair Planners" voor de eigen website, e-mailhandtekening en drukwerk, klikbaar naar de pagina van het kantoor in de adviseurszoeker</li>
<li>Vijf varianten (licht, donker, compact en een enkelvoudsversie voor kantoren met één planner), als SVG en PNG</li>
<li>Het kantoor wordt als bedrijf opgenomen in de adviseurszoeker op hypothecairplanner.nl, naast de individuele planners</li>
<li>Voorwaarde: er werkt ten minste één Erkend Hypothecair Planner. Het secretariaat controleert jaarlijks; vertrekt de laatste planner, dan vervallen badge en vermelding</li>
</ul><p class="kp-prijs"><span>bijdrage per kantoor per jaar</span><strong>€ 750</strong></p></article>
<p class="kp-noot">De badge zegt dat er planners bij het kantoor werken, niet dat het kantoor zelf een keurmerk heeft. De titel Erkend Hypothecair Planner is persoonsgebonden en blijft dat.</p></section>

<section class="kp-cta"><h2>Meer weten over het kennispartnerschap?</h2>
<p>Aanmelden en vragen via het secretariaat. Mist u een vorm van samenwerking of heeft u een idee dat hier niet tussen staat? Laat het ons weten.</p>
<p><a class="btn-mint" href="{MAIL}">info@hypothecairplanner.nl</a></p>
<p>De Wel 14-16, 3871 MV Hoevelaken · <a href="tel:+31332542012">033 – 2542012</a></p>
<p class="kp-noot">Aan deze pagina kunnen geen rechten worden ontleend; de partnerovereenkomst is leidend.</p></section>
</div></section>'''
    inhoud, scripts = sv.beveilig(inhoud)
    pagina('kennispartner.html', 'Kennispartner worden van de NVHP',
           'Kennispartnerschap 2027: bereik de circa 1.200 Erkend Hypothecair Planners met webinars, partnerclasses, onderzoek en meer. Waarom partner worden, de tien vormen, kostenbijdragen en spelregels.',
           None, None, [('Kennispartner worden', None)], inhoud, scripts=scripts,
           og={'kicker': 'Kennispartnerschap 2027', 'titel': 'Kennispartner worden van de NVHP', 'sub': 'Bereik de bovenste zes procent van de hypotheekadviseurs'})
