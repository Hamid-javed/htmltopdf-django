# Cold Water Bill PDF Generator

Django app that generates cold water bill PDFs from an HTML template using Playwright.

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
```

The `/extra` route tries WeasyPrint first; on Windows (no GTK) it falls back to Playwright.

## Run

```bash
python manage.py runserver
```

- **Cold water bill:** `http://127.0.0.1:8000/` – fill form, click **Generate PDF** (Playwright)
- **Utility statement:** `http://127.0.0.1:8000/extra/` – fill form, click **Generate PDF** (WeasyPrint)

## How PDF generation works

1. User submits the form → `bill_form` view receives POST data
2. Form data is validated and passed to `generate_cold_water_pdf()`
3. Context is built (customer details, usage, meter readings, logo URL)
4. Django renders `bill_coldwater_demo.html` with that context → HTML string
5. HTML is written to a temp file, then opened in headless Chromium (Playwright)
6. Playwright renders the page and calls `page.pdf()` → PDF bytes
7. Temp file is deleted; PDF is returned as a file download

## Tech

- **Django** – form handling and template rendering
- **Playwright** – headless Chromium to convert HTML → PDF

## Structure

- `cold_water_template/bill_coldwater_demo.html` – bill template
- `generatepdf/` – form and PDF generation logic

See `PLAYWRIGHT_SETUP.md` for troubleshooting.
