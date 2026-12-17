"""Text helpers: clean MyGES course titles and short room names."""

import re

# "T1 - Anglais pro" / "T2 : Linux" -> "Anglais pro" (tranche prefix)
_TRANCHE_RE = re.compile(r"^\s*T\d+\s*[-–:]?\s*", re.IGNORECASE)
# "Quai 12 - 502" -> "502" (trailing room number)
_ROOM_NUM_RE = re.compile(r"(\d{2,4}\s*[A-Za-z]?)\s*$")


def clean_name(name: str) -> str:
    """Remove the 'T1 - ' style prefix from a course name."""
    cleaned = _TRANCHE_RE.sub("", name or "").strip()
    return cleaned or (name or "").strip()


def short_room(rooms) -> str:
    """Return a short room label (e.g. '502'), or '' if there is no room."""
    labels = []
    for room in rooms or []:
        full = (room.get("name") or "").strip()
        if not full:
            continue
        match = _ROOM_NUM_RE.search(full)
        labels.append(match.group(1).replace(" ", "") if match else full)
    return ", ".join(labels)


def build_summary(evt: dict, default: str, prefix: str = "") -> str:
    """Build the event title: '<prefix> : <course> (<room>)'."""
    summary = clean_name(evt.get("name") or default)
    room = short_room(evt.get("rooms"))
    if room:
        summary = f"{summary} ({room})"
    if prefix:
        summary = f"{prefix} : {summary}"
    return summary
