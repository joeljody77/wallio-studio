"""Bounded, single-use forwarding. No HA events, entities, files or inbox."""
import base64
from dataclasses import dataclass
import time
import unicodedata

CHUNK = 96 * 1024
LIMIT = 8 * 1024 * 1024 + 64
MAX_COUNT = (LIMIT + CHUNK - 1) // CHUNK
ARTWORK = ("pulse", "dashboard")


@dataclass
class Session:
    target: object
    sub: int
    until: float
    artwork: str | None = None
    name: str = ""
    sender: object = None
    index: int = 0
    count: int = 0


class Relay:
    def __init__(self):
        self.sessions = {}

    def listen(self, target, sub, key, artwork=None, name=""):
        if artwork is not None and artwork not in ARTWORK:
            raise ValueError
        if (not isinstance(name, str) or len(name) > 32 or name != name.strip()
                or (name and (artwork is None or not name[0].isalnum()))
                or any(not (ch.isalnum() or ch in " ._()'-" or
                            unicodedata.category(ch).startswith("M")) for ch in name)):
            raise ValueError
        if len(key) != 44 or len(self.sessions) >= 12 or key in self.sessions:
            raise ValueError
        raw = base64.b64decode(key, validate=True)
        if len(raw) != 32 or base64.b64encode(raw).decode() != key:
            raise ValueError
        sessions = self.sessions.values()
        if (any(s.target is target for s in sessions)
                or sum(s.target.user.id == target.user.id for s in sessions) >= 4):
            raise ValueError
        session = self.sessions[key] = Session(target, sub, time.monotonic() + 300, artwork, name)
        return session

    def remove(self, key, session):
        if self.sessions.get(key) is session:
            del self.sessions[key]

    def available(self, artwork="pulse"):
        if artwork not in ARTWORK:
            raise ValueError
        now = time.monotonic()
        return [k for k, s in self.sessions.items()
                if s.until > now and s.sender is None and s.artwork in (None, artwork)]

    def send(self, sender, key, index, count, data, artwork="pulse"):
        s = self.sessions.get(key)
        if (s is None or time.monotonic() >= s.until or sender is s.target
                or artwork not in ARTWORK or s.artwork not in (None, artwork)
                or type(index) is not int or type(count) is not int
                or not 0 <= index < count <= MAX_COUNT or index != s.index
                or (index and (s.sender is not sender or count != s.count))
                or not 0 < len(data) <= CHUNK * 4 // 3):
            raise ValueError
        length = len(base64.b64decode(data, validate=True))
        if not length or (index + 1 < count and length != CHUNK) or index * CHUNK + length > LIMIT:
            raise ValueError
        # A legacy tablet announces only a key. Bind even this session to the
        # first accepted destination for the remainder of the transfer.
        s.artwork = artwork
        s.sender, s.index, s.count = sender, index + 1, count
        if s.index == count:
            self.remove(key, s)
        s.target.send_event(s.sub, {"index": index, "count": count, "data": data})
        return s
