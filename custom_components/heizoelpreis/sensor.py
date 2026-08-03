"""Sensor platform for Heizoelpreis integration."""
from __future__ import annotations

import json
import logging
import xml.etree.ElementTree as ET
from datetime import timedelta

import aiohttp

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import (
    CoordinatorEntity,
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import (
    CONF_AMOUNT,
    CONF_COUNTRY,
    CONF_UNLOADING_POINTS,
    CONF_ZIP_CODE,
    COUNTRY_CH,
    COUNTRY_DE,
    DOMAIN,
    SCAN_INTERVAL_SECONDS,
    URL_CH,
    URL_DE,
    USER_AGENT,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Heizoelpreis sensor from a config entry."""
    coordinator = HeizoelpreisCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    async_add_entities([HeizoelpreisSensor(coordinator, entry)])


class HeizoelpreisCoordinator(DataUpdateCoordinator[float]):
    """Coordinator to fetch the heating oil price."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize."""
        self._country: str = entry.data[CONF_COUNTRY]
        self._zip_code: str = entry.data[CONF_ZIP_CODE]
        self._amount: int = entry.data[CONF_AMOUNT]
        self._unloading_points: int = entry.data[CONF_UNLOADING_POINTS]

        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=SCAN_INTERVAL_SECONDS),
        )

    async def _async_update_data(self) -> float:
        """Fetch latest price from API."""
        if self._country == COUNTRY_DE:
            url = URL_DE.format(
                zip_code=self._zip_code,
                amount=self._amount,
                unloading_points=self._unloading_points,
            )
        else:
            url = URL_CH.format(
                zip_code=self._zip_code,
                amount=self._amount,
                unloading_points=self._unloading_points,
            )

        headers = {"User-Agent": USER_AGENT}
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url, headers=headers, timeout=aiohttp.ClientTimeout(total=15)
                ) as resp:
                    if resp.status != 200:
                        raise UpdateFailed(f"HTTP {resp.status} from API")
                    text = await resp.text()
        except aiohttp.ClientError as err:
            raise UpdateFailed(f"Error communicating with API: {err}") from err

        try:
            if self._country == COUNTRY_DE:
                return _parse_de(text)
            return _parse_ch(text)
        except Exception as err:
            raise UpdateFailed(f"Error parsing API response: {err}") from err


def _parse_de(text: str) -> float:
    """Parse heizoel24.de XML response and return price as float."""
    root = ET.fromstring(text)
    # Price element text looks like "89,50"
    price_el = root.find(".//price")
    if price_el is None or not price_el.text:
        raise ValueError("Price element not found in XML response")
    return float(price_el.text.replace(",", "."))


def _parse_ch(text: str) -> float:
    """Parse heizoel24.ch JSON response and return the best price as float."""
    data = json.loads(text)
    if not isinstance(data, list) or len(data) == 0:
        raise ValueError("Unexpected JSON structure from CH API")
    # The list contains offer objects; pick the lowest price
    prices = []
    for offer in data:
        price = offer.get("price") or offer.get("totalPrice") or offer.get("Price")
        if price is not None:
            prices.append(float(str(price).replace(",", ".")))
    if not prices:
        raise ValueError("No price found in CH API response")
    return min(prices)


class HeizoelpreisSensor(CoordinatorEntity[HeizoelpreisCoordinator], SensorEntity):
    """Sensor entity for heating oil price."""

    _attr_device_class = SensorDeviceClass.MONETARY
    _attr_state_class = SensorStateClass.TOTAL

    def __init__(
        self, coordinator: HeizoelpreisCoordinator, entry: ConfigEntry
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._entry = entry
        country: str = entry.data[CONF_COUNTRY]
        self._attr_unique_id = entry.entry_id
        self._attr_name = f"Heizoelpreis ({country.upper()})"
        self._attr_native_unit_of_measurement = "EUR" if country == COUNTRY_DE else "CHF"

    @property
    def native_value(self) -> float | None:
        """Return the current price."""
        return self.coordinator.data
