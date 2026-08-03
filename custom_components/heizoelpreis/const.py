"""Constants for the Heizoelpreis integration."""
DOMAIN = "heizoelpreis"
PLATFORMS = ["sensor"]

CONF_COUNTRY = "country"
CONF_ZIP_CODE = "zip_code"
CONF_AMOUNT = "amount"
CONF_UNLOADING_POINTS = "unloading_points"

COUNTRY_DE = "de"
COUNTRY_CH = "ch"

DEFAULT_AMOUNT = 3000
DEFAULT_UNLOADING_POINTS = 1
SCAN_INTERVAL_SECONDS = 3600

URL_DE = (
    "https://www.heizoel24.de/DailyPriceXml.ashx"
    "?zipCode={zip_code}&litre={amount}&unloadingpoints={unloading_points}"
)
URL_CH = (
    "https://www.heizoel24.ch/heizoel/angebotsliste"
    "?zipCode={zip_code}&amount={amount}&stations={unloading_points}"
    "&product=12&options=5,24,-2,11,9&cn=0&ap=0"
)

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0"
)
