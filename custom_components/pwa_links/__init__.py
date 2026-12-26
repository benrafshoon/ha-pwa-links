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

from .const import (
    DOMAIN,
    FRONTEND_URL,
    PROTOCOL_QUERY_PARAM,
    PROTOCOL_SCHEME,
    VERSION,
)

REGISTERED_KEY = f"{DOMAIN}_registered"
JS_FILE_PATH = Path(__file__).parent / "frontend" / "pwa-links.js"


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up PWA Links from a UI config entry."""
    if not hass.data.get(REGISTERED_KEY):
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
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a PWA Links config entry."""
    return True
