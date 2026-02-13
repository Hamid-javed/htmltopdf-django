from django import forms


class ColdWaterBillForm(forms.Form):
    """Form to collect data for the cold water bill PDF."""

    # Header
    vat_number = forms.CharField(
        label="VAT number",
        max_length=20,
        initial="322 5753 15",
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 322 5753 15"}),
    )
    customer_name = forms.CharField(
        label="Customer name",
        max_length=200,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Ms K Drazek"}),
    )
    address_line1 = forms.CharField(
        label="Address line 1",
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 9 West Wing, Bramall Place"}),
    )
    address_line2 = forms.CharField(
        label="Address line 2",
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "Jubilee Drive, Hampshire"}),
    )
    address_line3 = forms.CharField(
        label="Address line 3",
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input"}),
    )
    town = forms.CharField(
        label="Town / city",
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input"}),
    )
    postcode = forms.CharField(
        label="Postcode",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. GU52 8AY"}),
    )

    # Bill banner
    issue_date = forms.CharField(
        label="Bill date",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY e.g. 31/12/2025"}),
    )
    period_start = forms.CharField(
        label="Period start",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY"}),
    )
    period_end = forms.CharField(
        label="Period end",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY"}),
    )
    customer_reference = forms.CharField(
        label="Customer reference",
        max_length=50,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. HD33910090017"}),
    )

    # What you owe
    total_due = forms.CharField(
        label="Total due",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £7.84"}),
    )
    payment_days = forms.CharField(
        label="Payment within (days)",
        max_length=5,
        initial="28",
        widget=forms.TextInput(attrs={"class": "form-input"}),
    )

    # Usage
    usage_m3 = forms.CharField(
        label="Usage (m³)",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 7.00"}),
    )
    days_in_period = forms.CharField(
        label="Days in period",
        max_length=5,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 92"}),
    )
    rate_per_unit = forms.CharField(
        label="Rate per unit",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £0.0852"}),
    )
    usage_total = forms.CharField(
        label="Usage total",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £7.84"}),
    )

    # Meter readings (two rows for simplicity)
    meter_date_1 = forms.CharField(
        label="Meter reading 1 – date",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY"}),
    )
    meter_value_1 = forms.CharField(
        label="Meter reading 1 – value (m³)",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 370"}),
    )
    meter_date_2 = forms.CharField(
        label="Meter reading 2 – date",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY"}),
    )
    meter_value_2 = forms.CharField(
        label="Meter reading 2 – value (m³)",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. 363"}),
    )


class ExtraStatementForm(forms.Form):
    """Form for the utility account statement (Dextra Court style) PDF."""

    customer_name = forms.CharField(
        label="Customer name",
        max_length=200,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Mr Bird"}),
    )
    address_line1 = forms.CharField(
        label="Address line 1",
        max_length=200,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Flat 5, Dextra Court"}),
    )
    address_line2 = forms.CharField(
        label="Address line 2",
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Chapel Hill"}),
    )
    town = forms.CharField(
        label="Town",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Basingstoke"}),
    )
    postcode = forms.CharField(
        label="Postcode",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. RG21 5UH"}),
    )
    customer_reference = forms.CharField(
        label="Customer reference",
        max_length=50,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. OD80200065UTIL"}),
    )
    statement_date = forms.CharField(
        label="Statement date",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "DD/MM/YYYY e.g. 31/12/2025"}),
    )
    water_bill = forms.CharField(
        label="Water bill this quarter",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £56.37"}),
    )
    electric_bill = forms.CharField(
        label="Electric bill this quarter",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £233.13"}),
    )
    cold_water_bill = forms.CharField(
        label="Cold water bill this quarter (optional)",
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £12.00"}),
    )
    hot_water_bill = forms.CharField(
        label="Hot water bill this quarter (optional)",
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £18.50"}),
    )
    heating_bill = forms.CharField(
        label="Heating bill this quarter (optional)",
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £45.00"}),
    )
    balance = forms.CharField(
        label="Your balance on statement date",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £861.59"}),
    )
    total_owe = forms.CharField(
        label="Total you owe",
        max_length=20,
        widget=forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. £1151.10"}),
    )
