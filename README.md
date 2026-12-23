# info.hypothecairplanner.nl

Materialen voor de Hypothecair Planner, in de huisstijl van hypothecairplanner.nl (GitHub Pages).

- `index.html`: startpagina (gebouwd door `tools/home.py`). Consumenten Marketing staat in `consumenten-marketing.html`; `marketing-materialen.html` stuurt daarheen door.
- `brochures.html` – NVHP-brochures, ook als persoonlijke PDF (naam, logo, foto, contact) via `assets/brochure.js` + pdf-lib (lokaal in `assets/vendor/`)
- `materialen.html` – overzicht materialen
- `branchenieuws.html` + `nieuws-*.html` – Branchenieuws (oud adres `nvhp-nieuws.html` stuurt door), uit `nieuws/artikelen.json` (kopie uit de repo finrecht)

Header, menu en footer: `python3 tools/bouw.py` (bouwt ook brochures, materialen en nieuws). Vereist `pdfinfo`/`pdftoppm` en Pillow.
Het adviseursprofiel wordt alleen in de browser bewaard (localStorage) en gedeeld tussen Consumenten Marketing en Brochures.

## Masterclasses
- `masterclasses.html` wordt gebouwd door `tools/masterclasses.py` uit `masterclasses/data.json` (kopie van de agenda op mc.hypothecairplanner.nl). Teksten, docentprofielen en FAQ zijn eigen redactie.
- De banner (`assets/mc-banner.js` + `assets/mc-banner-data.js`) staat op alle pagina's.
- `python3 tools/bouw.py` schrijft ook `sitemap.xml`, `robots.txt` en `llms.txt`.
- De agenda wordt elke dag om 04:17 UTC bijgewerkt door `.github/workflows/masterclasses.yml` (`node tools/masterclasses_ophalen.js` + `python3 tools/bouw.py`). Handmatig starten kan via Actions → Masterclasses bijwerken → Run workflow.

## Branchenieuws
- Elke maandag om 07:23 (Amsterdam) zoekt een geplande Claude-taak (in een vaste sessie met deze repo als bron, zodat pushen werkt) het nieuws van de afgelopen week, schrijft 4–10 berichten in `nieuws/artikelen.json`, bouwt de site (`python3 tools/bouw.py`), test en publiceert.
- Optioneel veld per bericht: `"consument": {"titel": …, "tekst": …}` – kort klantbericht in gewone taal; verschijnt op de berichtpagina als blok ‘Deel met je klanten’.
- De berichten zijn AI-samenvattingen van openbare bronnen; op elke berichtpagina staat een verantwoording.

## Marketingstudio
- `marketingstudio.html` (gebouwd door `tools/studio.py`, inhoud in `tools/studio_data.py`, logica in `assets/studio.js`): LinkedIn-carrousel (PDF), story (PNG), flyer A5 met QR-code (PDF), e-mailbanner, nieuwsbriefblok, videoscript, reviewkaartje A6, klantbrieven, checklists en jaarplanner 2027 (.ics). Alles in de browser (canvas, pdf-lib, qrcode-generator 1.4.4, MIT).
- `rekenhulp.html` en `adviseur.html`: adviseursgegevens via de URL (n, k, t, e, w, lu, r); geen opslag op een server. Niet in de sitemap (noindex).
- Foto's in `assets/img/hp/` komen van hypothecairplanner.nl.

## Stap voor stap uitleg over een hypotheek
- Pagina `stap-voor-stap.html`, gebouwd door `tools/stapvoorstap.py` uit `tools/stapvoorstap_data.json` (31 hoofdstukken, editie 2027).
- Stijl volgens het Handboek NVHP-brochures (deel B). Bewuste uitzondering op de omvangregel (4, 8 of 12 pagina's): dit naslagboekje telt circa 42 A4-pagina's. Akkoord van de eigenaar, december 2026.
- Jaarlijks in november nalopen: bedragen, tarieven, de fictieve rentetabel en het versienummer (`VERSIE` in `tools/stapvoorstap.py`).

## Brochures volgens het handboek
- Pagina `brochures-handboek.html` en per brochure `brochure-<slug>.html` (+ `-embed.html` voor een iframe), gebouwd door `tools/hb.py` uit `tools/hb/<slug>.json`.
- Opzet volgens het Handboek NVHP-brochures (`brochures/handboek-nvhp-brochures.pdf`): omslag, inleiding, uitleg, momenten, voorbeeld, checklist, de planner, afsluiting. Bestaande brochures met meer inhoud hebben extra uitlegpagina's (12 pagina's); nieuwe brochures houden 8 pagina's aan.
- Algemene PDF's (zonder kantoorgegevens) staan in `brochures/handboek/`; ze worden met Playwright gemaakt uit de pagina zelf en na een tekstwijziging opnieuw gemaakt.
- `tools/hb/CONTROLE.md` bevat per brochure de punten die vóór publicatie moeten worden nagelopen.
- De oude brochures (pagina-afbeeldingen) staan voorlopig nog op `brochures.html`, ter vergelijking.
- `stap-voor-stap.html` staat achter een wachtwoord (inhoud versleuteld; sleutel in `tools/slot.json`). Let op: deze repo is openbaar, dus de brontekst in `tools/` is voor technische bezoekers wel leesbaar.
