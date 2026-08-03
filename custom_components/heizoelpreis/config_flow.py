"""Config flow for Heizoelpreis integration."""
from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Any

import aiohttp
import voluptuous as vol

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult

from .const import (
    CONF_AMOUNT,
    CONF_COUNTRY,
    CONF_UNLOADING_POINTS,
    CONF_ZIP_CODE,
    COUNTRY_CH,
    COUNTRY_DE,
    DEFAULT_AMOUNT,
    DEFAULT_UNLOADING_POINTS,
    DOMAIN,
    URL_CH,
    URL_DE,
    USER_AGENT,
)


async def _validate_connection(
    country: str, zip_code: str, amount: int, unloading_points: int
) -> str | None:
    """Return an error key if the API call fails, else None."""
    if country == COUNTRY_DE:
        url = URL_DE.format(
            zip_code=zip_code, amount=amount, unloading_points=unloading_points
        )
    else:
        url = URL_CH.format(
            zip_code=zip_code, amount=amount, unloading_points=unloading_points
        )

    headers = {"User-Agent": USER_AGENT}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=15)) as resp:
                if resp.status != 200:
                    return "cannot_connect"
                text = await resp.text()

        if country == COUNTRY_DE:
            root = ET.fromstring(text)
            price_el = root.find(".//price")
            if price_el is None or not price_el.text:
                return "invalid_response"
        else:
            import json
            data = json.loads(text)
            # CH API returns a list of offers; just verify it's a non-empty list
            if not isinstance(data, list) or len(data) == 0:
                return "invalid_response"

    except aiohttp.ClientError:
        return "cannot_connect"
    except Exception:  # noqa: BLE001
        return "invalid_response"

    return None


class HeizoelpreisConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Heizoelpreis."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            error = await _validate_connection(
                user_input[CONF_COUNTRY],
                user_input[CONF_ZIP_CODE],
                user_input[CONF_AMOUNT],
                user_input[CONF_UNLOADING_POINTS],
            )
            if error:
                errors["base"] = error
            else:
                await self.async_set_unique_id(
                    f"{user_input[CONF_COUNTRY]}_{user_input[CONF_ZIP_CODE]}_{user_input[CONF_AMOUNT]}_{user_input[CONF_UNLOADING_POINTS]}"
                )
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"Heizoelpreis ({user_input[CONF_COUNTRY].upper()} {user_input[CONF_ZIP_CODE]})",
                    data=user_input,
                )

        schema = vol.Schema(
            {
                vol.Required(CONF_COUNTRY, default=COUNTRY_DE): vol.In(
                    [COUNTRY_DE, COUNTRY_CH]
                ),
                vol.Required(CONF_ZIP_CODE): str,
                vol.Required(CONF_AMOUNT, default=DEFAULT_AMOUNT): vol.All(
                    int, vol.Range(min=500)
                ),
                vol.Required(
                    CONF_UNLOADING_POINTS, default=DEFAULT_UNLOADING_POINTS
                ): vol.All(int, vol.Range(min=1)),
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
            errors=errors,
        )
