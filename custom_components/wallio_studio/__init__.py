"""Wallio Studio. The tablet selects and approves its own artwork."""
import asyncio
from pathlib import Path

import probatio as p

from homeassistant.components import frontend, panel_custom, websocket_api as ws
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import callback

from . import artwork
from .relay import Relay

DOMAIN = "wallio_studio"
PATH = "wallio-studio"
SCRIPT = "/wallio_studio_static/panel.js"


async def async_setup(hass, config):
    """Register routes only once, including across entry reloads."""
    await hass.http.async_register_static_paths([
        StaticPathConfig(SCRIPT, str(Path(__file__).with_name("panel.js")), False)
    ])
    for command in (listen, tablets, send, requirements, listen_artwork, artwork_tablets, send_artwork):
        ws.async_register_command(hass, command)
    return True


async def async_setup_entry(hass, entry):
    await panel_custom.async_register_panel(
        hass, frontend_url_path=PATH, webcomponent_name="wallio-studio-panel",
        sidebar_title="Wallio Studio", sidebar_icon="mdi:home-lightning-bolt",
        module_url=SCRIPT + "?v=0.4.0", require_admin=True, embed_iframe=False,
    )
    try:
        entry.async_on_unload(artwork.register(hass))
    except Exception:
        frontend.async_remove_panel(hass, PATH)
        raise
    hass.data[DOMAIN] = Relay()
    return True


async def async_unload_entry(hass, entry):
    frontend.async_remove_panel(hass, PATH)
    relay = hass.data.pop(DOMAIN)
    for s in list(relay.sessions.values()):
        cancel = s.target.subscriptions.pop(s.sub, None)
        if cancel:
            cancel()
    return True


@ws.require_admin
@ws.websocket_command({p.Required("type"): "wallio_studio/artwork_requirements"})
@ws.async_response
async def requirements(hass, connection, msg):
    """No user-supplied tool names, arguments or templates."""
    if DOMAIN not in hass.data or msg.keys() != {"id", "type"}:
        connection.send_error(msg["id"], "unavailable", "Cannot read instructions")
        return
    data = await artwork.get_requirements(hass, connection.context(msg))
    connection.send_result(msg["id"], data)


@ws.websocket_command({p.Required("type"): "wallio_studio/listen", p.Required("key"): str})
def listen(hass, connection, msg):
    """Legacy tablets advertise only a key."""
    _listen(hass, connection, msg, None)


@ws.websocket_command({
    p.Required("type"): "wallio_studio/listen_artwork",
    p.Required("key"): str, p.Required("artwork"): str, p.Required("name"): str,
})
def listen_artwork(hass, connection, msg):
    _listen(hass, connection, msg, msg["artwork"])


def _listen(hass, connection, msg, artwork_type):
    sub, key = msg["id"], msg["key"]
    try:
        relay = hass.data[DOMAIN]
        session = relay.listen(connection, sub, key, artwork_type, msg.get("name", ""))
    except (KeyError, ValueError):
        connection.send_error(sub, "unavailable", "Cannot start session")
        return

    @callback
    def cancel():
        timer.cancel()
        relay.remove(key, session)

    def expire():
        if connection.subscriptions.get(sub) is cancel:
            connection.subscriptions.pop(sub)
        cancel()

    timer = asyncio.get_running_loop().call_later(300, expire)
    connection.subscriptions[sub] = cancel
    connection.send_result(sub)


@ws.require_admin
@ws.websocket_command({p.Required("type"): "wallio_studio/tablets"})
def tablets(hass, connection, msg):
    relay = hass.data.get(DOMAIN)
    connection.send_result(msg["id"], relay.available() if relay else [])


@ws.require_admin
@ws.websocket_command({
    p.Required("type"): "wallio_studio/artwork_tablets", p.Required("artwork"): str,
})
def artwork_tablets(hass, connection, msg):
    try:
        relay = hass.data[DOMAIN]
        targets = [{"key": key, "legacy": relay.sessions[key].artwork is None,
                    "name": relay.sessions[key].name}
                   for key in relay.available(msg["artwork"])]
    except (KeyError, ValueError):
        connection.send_error(msg["id"], "unavailable", "Cannot list tablets")
        return
    connection.send_result(msg["id"], targets)


@ws.require_admin
@ws.websocket_command({
    p.Required("type"): "wallio_studio/send",
    p.Required("key"): str, p.Required("index"): int,
    p.Required("count"): int, p.Required("data"): str,
})
def send(hass, connection, msg):
    _forward(hass, connection, msg, "pulse")


@ws.require_admin
@ws.websocket_command({
    p.Required("type"): "wallio_studio/send_artwork", p.Required("artwork"): str,
    p.Required("key"): str, p.Required("index"): int,
    p.Required("count"): int, p.Required("data"): str,
})
def send_artwork(hass, connection, msg):
    _forward(hass, connection, msg, msg["artwork"])


def _forward(hass, connection, msg, artwork_type):
    try:
        session = hass.data[DOMAIN].send(
            connection, msg["key"], msg["index"], msg["count"], msg["data"], artwork_type
        )
    except (KeyError, ValueError):
        connection.send_error(msg["id"], "unavailable", "Cannot forward artwork")
        return
    if session.index == session.count:
        cancel = session.target.subscriptions.pop(session.sub, None)
        if cancel:
            cancel()
    connection.send_result(msg["id"])
