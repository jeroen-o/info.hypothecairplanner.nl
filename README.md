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
- Elke maandag om 07:23 (Amsterdam) zoekt een geplande Claude-taak het nieuws van de afgelopen week, schrijft 4–10 berichten in `nieuws/artikelen.json`, bouwt de site (`python3 tools/bouw.py`), test en publiceert.
- De berichten zijn AI-samenvattingen van openbare bronnen; op elke berichtpagina staat een verantwoording.
