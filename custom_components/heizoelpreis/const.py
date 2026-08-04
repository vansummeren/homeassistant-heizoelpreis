"""Constants for the Heizoelpreis integration."""
DOMAIN = "heizoelpreis"
PLATFORMS = ["sensor"]

CONF_COUNTRY = "country"
CONF_ZIP_CODE = "zip_code"
CONF_AMOUNT = "amount"
CONF_UNLOADING_POINTS = "unloading_points"
CONF_SCAN_INTERVAL_HOURS = "scan_interval_hours"

COUNTRY_DE = "de"
COUNTRY_CH = "ch"
COUNTRY_AT = "at"

COUNTRY_URLS = {
    COUNTRY_DE: (
        "https://www.heizoel24.de/DailyPriceXml.ashx"
        "?zipCode={zip_code}&litre={amount}&unloadingpoints={unloading_points}"
    ),
    COUNTRY_CH: (
        "https://www.heizoel24.ch/DailyPriceXml.ashx"
        "?zipCode={zip_code}&litre={amount}&unloadingpoints={unloading_points}"
    ),
    COUNTRY_AT: (
        "https://www.heizoel24.at/DailyPriceXml.ashx"
        "?zipCode={zip_code}&litre={amount}&unloadingpoints={unloading_points}"
    ),
}

DEFAULT_AMOUNT = 3000
DEFAULT_UNLOADING_POINTS = 1
DEFAULT_SCAN_INTERVAL_HOURS = 24

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0"
)
