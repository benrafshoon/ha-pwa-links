"""Unit tests for PWA Links backend registration."""

from __future__ import annotations

import asyncio
import sys
import types
from types import SimpleNamespace


def _install_stubs() -> dict[str, object]:
    recorded: dict[str, object] = {
        "static_paths": [],
        "extra_js": [],
        "manifest_keys": {},
    }

    def _pkg(name: str) -> types.ModuleType:
        mod = types.ModuleType(name)
        mod.__path__ = []
        sys.modules[name] = mod
        return mod

    for name in ("homeassistant", "homeassistant.components", "homeassistant.helpers"):
        if name not in sys.modules:
            _pkg(name)

    core_mod = types.ModuleType("homeassistant.core")
    core_mod.HomeAssistant = object
    sys.modules["homeassistant.core"] = core_mod

    ce_mod = types.ModuleType("homeassistant.config_entries")
    ce_mod.ConfigEntry = object
    sys.modules["homeassistant.config_entries"] = ce_mod

    fe_mod = types.ModuleType("homeassistant.components.frontend")
    fe_mod.add_extra_js_url = lambda hass, url: recorded["extra_js"].append(url)
    fe_mod.add_manifest_json_key = lambda key, val: recorded["manifest_keys"].__setitem__(key, val)
    sys.modules["homeassistant.components.frontend"] = fe_mod
    sys.modules["homeassistant.components"].frontend = fe_mod

    http_mod = types.ModuleType("homeassistant.components.http")
    http_mod.StaticPathConfig = lambda url, path, cache_headers=False: (url, path, cache_headers)
    sys.modules["homeassistant.components.http"] = http_mod

    cv_mod = types.ModuleType("homeassistant.helpers.config_validation")
    cv_mod.empty_config_schema = lambda domain: (lambda cfg: cfg)
    sys.modules["homeassistant.helpers.config_validation"] = cv_mod
    sys.modules["homeassistant.helpers"].config_validation = cv_mod

    typing_mod = types.ModuleType("homeassistant.helpers.typing")
    typing_mod.ConfigType = dict
    sys.modules["homeassistant.helpers.typing"] = typing_mod

    return recorded


RECORDED = _install_stubs()

from custom_components.pwa_links import async_setup, async_setup_entry  # noqa: E402


def test_registers_manifest_keys_and_js_once():
    async def _register_static_paths(paths):
        RECORDED["static_paths"].extend(paths)

    hass = SimpleNamespace(
        data={},
        http=SimpleNamespace(async_register_static_paths=_register_static_paths),
    )

    assert asyncio.run(async_setup(hass, {"pwa_links": {}})) is True
    assert asyncio.run(async_setup_entry(hass, SimpleNamespace())) is True

    assert len(RECORDED["static_paths"]) == 1
    assert RECORDED["extra_js"] == ["/pwa_links/pwa-links.js?v=1.0.0"]
    assert RECORDED["manifest_keys"] == {
        "protocol_handlers": [
            {"protocol": "web+homeassistant", "url": "/?ha_protocol=%s"}
        ],
        "launch_handler": {"client_mode": ["focus-existing", "auto"]},
    }
