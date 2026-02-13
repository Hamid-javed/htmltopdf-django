# Playwright PDF Generation Setup

This project uses **Playwright** to generate PDFs from HTML templates. Playwright uses a real browser engine (Chromium) to render HTML with full CSS support, ensuring pixel-perfect PDFs.

## Installation

1. **Install Playwright Python package:**

   ```bash
   pip install playwright
   ```

2. **Install Chromium browser (required):**

   ```bash
   playwright install chromium
   ```

   This downloads the Chromium browser that Playwright uses in headless mode.

## How It Works

1. **Form Submission:** User fills out the bill form and clicks "Generate PDF"
2. **Template Rendering:** Django renders the HTML template (`bill_coldwater_demo.html`) with the form data
3. **Temporary File:** The rendered HTML is saved to a temporary file
4. **Browser Rendering:** Playwright opens the HTML file in a headless Chromium browser
5. **PDF Generation:** Playwright generates a PDF with A4 page settings
6. **Download:** The PDF is returned to the user as a download

## Advantages of Playwright

- ✅ **Full CSS Support:** Flexbox, gradients, transforms, etc. all work perfectly
- ✅ **Works on Windows:** No need for GTK or other system libraries
- ✅ **Pixel-Perfect:** Uses real browser rendering engine
- ✅ **Image Support:** Handles images (including file:// URLs) seamlessly
- ✅ **Background Colors:** Includes gradients and background colors in PDF

## Troubleshooting

**Error: "Playwright is not installed"**

- Run: `pip install playwright`
- Then: `playwright install chromium`

**Error: "Browser not found"**

- Run: `playwright install chromium`

**PDF generation fails silently**

- Check Django logs for error messages
- Ensure the logo.png file exists in `cold_water_template/` directory
- Verify all form fields are filled correctly

## Performance

- First PDF generation may take 2-3 seconds (browser startup)
- Subsequent generations are faster (~1-2 seconds)
- Playwright reuses browser instances when possible
