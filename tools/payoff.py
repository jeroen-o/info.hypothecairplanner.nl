"""De pay-off 'Voor een hypotheek die kl♥pt' in kant-en-klare formaten (beelden uit tools/payoff.js)."""
import os
from bouw import pagina, e, R

ITEMS = [  # bestand, naam, formaat, waarvoor, donkere ondergrond in de voorvertoning
    ('payoff-vierkant-wit.png', 'Vierkant, wit', '1080 × 1080', 'Bericht op LinkedIn, Facebook of Instagram.', False),
    ('payoff-vierkant-blauw.png', 'Vierkant, blauw', '1080 × 1080', 'Bericht op social media, of als profielomslag.', False),
    ('payoff-kloppend-hart.gif', 'Kloppend hart (bewegend)', '600 × 600, gif', 'In een e-mail, nieuwsbrief of presentatie: het hart klopt.', False),
    ('payoff-story.png', 'Story', '1080 × 1920', 'Instagram-, Facebook- of WhatsApp-status.', False),
    ('payoff-sticker-rond.png', 'Ronde sticker', '1000 × 1000, transparant', 'Als sticker op een offertemap, envelop of laptop, of als profielfoto.', True),
    ('payoff-linkedin-omslag.png', 'LinkedIn-omslag', '1584 × 396', 'Omslagfoto boven je LinkedIn-profiel of bedrijfspagina.', False),
    ('payoff-e-mailbanner.png', 'E-mailbanner', '1200 × 240', 'Onder je e-mailhandtekening (toon hem op 600 pixels breed).', False),
    ('payoff-vergaderachtergrond.png', 'Achtergrond videogesprek', '1920 × 1080', 'Virtuele achtergrond in Teams, Zoom of Google Meet.', False),
    ('payoff-telefoonachtergrond.png', 'Telefoonachtergrond', '1170 × 2532', 'Achtergrond op je telefoon.', False),
    ('payoff-poster-a4.png', 'Poster A4', '2480 × 3508 (300 dpi)', 'Afdrukken en ophangen op kantoor of in de wachtruimte.', False),
    ('payoff-transparant-blauw.png', 'Losse regel, blauw', '3000 × 520, transparant', 'Op een lichte ondergrond: in een offerte, presentatie of op je website.', False),
    ('payoff-transparant-wit.png', 'Losse regel, wit', '3000 × 520, transparant', 'Op een donkere ondergrond of over een foto.', True),
]

LOGO = [
    ('logo-vierkant.png', 'Logo, vierkant', '1080 × 1080', 'Bericht of profielfoto op social media.', False),
    ('logo-sticker-rond.png', 'Logo, ronde sticker', '1000 × 1000, transparant', 'Als sticker of ronde profielfoto.', True),
    ('logo-story.png', 'Logo, story', '1080 × 1920', 'Instagram-, Facebook- of WhatsApp-status.', False),
    ('logo-linkedin-omslag.png', 'Logo, LinkedIn-omslag', '1584 × 396', 'Omslagfoto boven je LinkedIn-profiel of bedrijfspagina.', False),
    ('logo-e-mailbanner.png', 'Logo, e-mailbanner', '1200 × 240', 'Onder je e-mailhandtekening (toon hem op 600 pixels breed).', False),
    ('logo-vergaderachtergrond.png', 'Logo, achtergrond videogesprek', '1920 × 1080', 'Virtuele achtergrond in Teams, Zoom of Google Meet.', False),
    ('logo-telefoonachtergrond.png', 'Logo, telefoonachtergrond', '1170 × 2532', 'Achtergrond op je telefoon.', False),
    ('logo-poster-a4.png', 'Logo, poster A4', '2480 × 3508 (300 dpi)', 'Afdrukken en ophangen op kantoor of in de wachtruimte.', False),
]


def kaarten(items, alt):
    k = []
    for f, naam, maat, waar, donker in items:
        kb = os.path.getsize(os.path.join(R, 'assets/payoff', f)) // 1024
        k.append(f'''<article class="po-kaart"><a class="po-beeld{' po-donker' if donker else ''}" href="assets/payoff/{f}" target="_blank" rel="noopener"><img src="assets/payoff/{f}" alt="{alt} – {e(naam.lower())}" loading="lazy"></a>
<div class="po-t"><h2>{e(naam)}</h2><p class="po-m">{e(maat)} · {kb} kB</p><p>{e(waar)}</p><p class="po-k"><a class="btn-n" href="assets/payoff/{f}" download>Downloaden</a></p></div></article>''')
    return ''.join(k)


def bouw():
    inhoud = f'''<section class="band top"><div class="wrap">
<h1 class="pag-h1">De pay-off: voor een hypotheek die kl<span class="hart" aria-hidden="true">&#9829;</span><span class="sr">o</span>pt</h1>
<div class="intro-box"><p class="kicker">Klaar voor gebruik</p><p>Een hypotheek is geen handtekening op één dag, maar een verbintenis die jaren meegaat. De pay-off vat in één regel samen waar de Hypothecair Planner voor staat. Hieronder staat hij in twaalf formaten, en het NVHP-logo in acht: voor social media, je e-mail, je videogesprekken, je telefoon en de muur van je kantoor.</p></div>
<div class="status-bar" role="note"><p><strong>Gebruik de beelden zoals ze zijn.</strong> Verander de tekst, de kleuren en het hart niet, vervorm ze niet en houd er wat witruimte omheen. De pay-off hoort bij de NVHP: gebruik hem alleen als je lid bent.</p></div>
<h2 class="po-kop">De pay-off</h2>
<div class="po-grid">{kaarten(ITEMS, 'Voor een hypotheek die klopt')}</div>
<h2 class="po-kop">Met het NVHP-logo</h2>
<p>Het logo bevat de pay-off al. Zet de losse pay-off er daarom niet direct onder of naast.</p>
<div class="po-grid">{kaarten(LOGO, 'Logo NVHP')}</div>
</div></section>'''
    pagina('pay-off.html', 'De pay-off: voor een hypotheek die klopt', 'De pay-off en het logo van de NVHP in twintig kant-en-klare formaten: social media, story, LinkedIn-omslag, e-mailbanner, sticker, achtergronden, poster en een kloppend hart.',
           'Materialen', None, [('Materialen', 'materialen.html'), ('Pay-off', None)], inhoud,
           og={'kicker': 'Materialen', 'titel': 'Voor een hypotheek die klopt', 'sub': 'Pay-off en logo in twintig formaten'})
