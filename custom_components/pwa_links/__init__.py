"""PWA Links Home Assistant integration.

Registers a `web+homeassistant://` PWA protocol handler and `focus-existing`
launch handler in Home Assistant's Web App Manifest so external links open
directly inside an installed Chrome/Edge PWA window without reloading an
already-open window.
"""

from __future__ import annotations

from pathlib import Path

from homeassistant.components import frontend
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType

from .const import (
    DOMAIN,
    FRONTEND_URL,
    PROTOCOL_QUERY_PARAM,
    PROTOCOL_SCHEME,
    VERSION,
)

CONFIG_SCHEMA = cv.empty_config_schema(DOMAIN)

REGISTERED_KEY = f"{DOMAIN}_registered"
JS_FILE_PATH = Path(__file__).parent / "frontend" / "pwa-links.js"


async def _async_register(hass: HomeAssistant) -> None:
    """Register manifest keys and frontend script once per HA runtime."""
    if hass.data.get(REGISTERED_KEY):
        return
    hass.data[REGISTERED_KEY] = True

    await hass.http.async_register_static_paths(
        [StaticPathConfig(FRONTEND_URL, str(JS_FILE_PATH), cache_headers=False)]
    )
    frontend.add_extra_js_url(hass, f"{FRONTEND_URL}?v={VERSION}")
    frontend.add_manifest_json_key(
        "protocol_handlers",
        [{"protocol": PROTOCOL_SCHEME, "url": f"/?{PROTOCOL_QUERY_PARAM}=%s"}],
    )
    frontend.add_manifest_json_key(
        "launch_handler",
        {"client_mode": ["focus-existing", "auto"]},
    )


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up PWA Links from configuration.yaml (if present)."""
    if DOMAIN in config:
        await _async_register(hass)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up PWA Links from a UI config entry."""
    await _async_register(hass)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a PWA Links config entry."""
    return True
