"""Config flow for PWA Links."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN


class PWALinksConfigFlow(ConfigFlow, domain=DOMAIN):
    """Single-instance setup flow for PWA Links."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Confirm setup of PWA Links."""
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        if user_input is not None:
            return self.async_create_entry(title="PWA Links", data={})

        return self.async_show_form(step_id="user")
