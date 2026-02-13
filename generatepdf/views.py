import tempfile
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string

from .forms import ColdWaterBillForm, ExtraStatementForm


def bill_form(request):
    """Show the cold water bill data form. On valid POST, generate PDF and return it."""
    if request.method == "POST":
        form = ColdWaterBillForm(request.POST)
        if form.is_valid():
            pdf_response = generate_cold_water_pdf(form.cleaned_data)
            if pdf_response is not None:
                return pdf_response
            messages.error(
                request,
                "PDF generation failed. Make sure Playwright is installed (pip install playwright && playwright install chromium).",
            )
    else:
        form = ColdWaterBillForm()

    return render(request, "generatepdf/bill_form.html", {"form": form})


def _build_bill_context(data, base_dir):
    """Build template context and logo URL for bill HTML."""
    logo_path = base_dir / "cold_water_template" / "logo.png"
    if logo_path.exists():
        vivid_logo_url = logo_path.as_uri()
    else:
        vivid_logo_url = ""

    meter_readings = [
        {"date": data["meter_date_1"], "value": data["meter_value_1"]},
        {"date": data["meter_date_2"], "value": data["meter_value_2"]},
    ]

    return {
        "vivid_logo_url": vivid_logo_url,
        "vat_number": data["vat_number"],
        "customer_name": data["customer_name"],
        "address_line1": data.get("address_line1") or "",
        "address_line2": data.get("address_line2") or "",
        "address_line3": data.get("address_line3") or "",
        "town": data.get("town") or "",
        "postcode": data.get("postcode") or "",
        "issue_date": data["issue_date"],
        "period_start": data["period_start"],
        "period_end": data["period_end"],
        "customer_reference": data["customer_reference"],
        "total_due": data["total_due"],
        "payment_days": data["payment_days"],
        "usage_m3": data["usage_m3"],
        "days_in_period": data["days_in_period"],
        "rate_per_unit": data["rate_per_unit"],
        "usage_calc_amount": data["usage_total"],
        "usage_total": data["usage_total"],
        "meter_readings": meter_readings,
    }


def _pdf_via_playwright(html_string):
    """Generate PDF using Playwright (headless browser). Returns bytes or None on failure."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None

    tmp_file_path = None
    try:
        # Create temporary HTML file
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".html", delete=False, encoding="utf-8"
        ) as tmp_file:
            tmp_file.write(html_string)
            tmp_file_path = tmp_file.name

        # Convert to file:// URL for Playwright
        html_file_url = Path(tmp_file_path).as_uri()

        with sync_playwright() as p:
            # Launch browser in headless mode
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # Set viewport to A4 size
            page.set_viewport_size({"width": 1240, "height": 1754})  # A4 at 96 DPI

            # Navigate to the HTML file
            page.goto(html_file_url)

            # Wait for page to load (including images)
            page.wait_for_load_state("networkidle")

            # Generate PDF with A4 settings
            pdf_bytes = page.pdf(
                format="A4",
                print_background=True,
                margin={"top": "10mm", "right": "10mm", "bottom": "10mm", "left": "10mm"},
            )

            browser.close()

        # Clean up temp file
        if tmp_file_path:
            Path(tmp_file_path).unlink(missing_ok=True)

        return pdf_bytes

    except Exception as e:
        # Clean up temp file on error
        if tmp_file_path:
            try:
                Path(tmp_file_path).unlink(missing_ok=True)
            except:
                pass
        return None


def generate_cold_water_pdf(data):
    """Build template context, render HTML, convert to PDF using Playwright, return HttpResponse."""
    base_dir = Path(settings.BASE_DIR)
    context = _build_bill_context(data, base_dir)

    # Render HTML template with data
    html_string = render_to_string(
        "cold_water_template/bill_coldwater_demo.html", context
    )

    # Generate PDF using Playwright
    pdf_bytes = _pdf_via_playwright(html_string)

    if pdf_bytes is None:
        return None

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="cold_water_bill.pdf"'
    return response


def extra_form(request):
    """Show the utility statement form. On valid POST, generate PDF via WeasyPrint and return it."""
    if request.method == "POST":
        form = ExtraStatementForm(request.POST)
        if form.is_valid():
            pdf_response = generate_extra_pdf(form.cleaned_data)
            if pdf_response is not None:
                return pdf_response
            messages.error(
                request,
                "PDF generation failed. Ensure Playwright is installed (pip install playwright && playwright install chromium).",
            )
    else:
        form = ExtraStatementForm()

    return render(request, "generatepdf/extra_form.html", {"form": form})


def _pdf_via_weasyprint(html_string, base_url):
    """Generate PDF using WeasyPrint. Returns bytes or None on failure.
    Note: WeasyPrint requires GTK on Windows (libgobject). If that fails, we fall back to Playwright.
    """
    try:
        from weasyprint import HTML

        doc = HTML(string=html_string, base_url=base_url)
        return doc.write_pdf()
    except (ImportError, OSError):
        return None


def generate_extra_pdf(data):
    """Build context, render HTML template, convert to PDF, return HttpResponse.
    Uses WeasyPrint when GTK is available (Linux/macOS), else falls back to Playwright.
    """
    base_dir = Path(settings.BASE_DIR)
    logo_path = base_dir / "cold_water_template" / "logo.png"
    vivid_logo_url = logo_path.as_uri() if logo_path.exists() else ""

    context = {
        "vivid_logo_url": vivid_logo_url,
        "customer_name": data["customer_name"],
        "address_line1": data["address_line1"],
        "address_line2": data.get("address_line2") or "",
        "town": data["town"],
        "postcode": data["postcode"],
        "customer_reference": data["customer_reference"],
        "statement_date": data["statement_date"],
        "water_bill": data["water_bill"],
        "electric_bill": data["electric_bill"],
        "cold_water_bill": data.get("cold_water_bill") or "",
        "hot_water_bill": data.get("hot_water_bill") or "",
        "heating_bill": data.get("heating_bill") or "",
        "balance": data["balance"],
        "total_owe": data["total_owe"],
    }

    html_string = render_to_string("extra_template/extra_statement.html", context)

    base_url = base_dir.as_uri() + "/"
    pdf_bytes = _pdf_via_weasyprint(html_string, base_url)

    if pdf_bytes is None:
        pdf_bytes = _pdf_via_playwright(html_string)

    if pdf_bytes is None:
        return None

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="utility_statement.pdf"'
    return response
