"""No credentials, options or network scan required."""
from homeassistant import config_entries


class WallioStudioConfigFlow(config_entries.ConfigFlow, domain="wallio_studio"):
    """Enable a single admin panel."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")
        if user_input is None:
            return self.async_show_form(step_id="user")
        return self.async_create_entry(title="Wallio Studio", data={})
