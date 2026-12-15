"""Helpers for the shelf pin toggle shortcut."""

import re


DEFAULT_SHELF_TOGGLE_SHORTCUT = "ctrl+win"
_MODIFIER_ORDER = ("ctrl", "alt", "shift", "win")
_MODIFIER_ALIASES = {
    "control": "ctrl",
    "meta": "win",
    "windows": "win",
    "super": "win",
}
_SPECIAL_KEYS = {
    "backspace", "delete", "down", "end", "enter", "escape", "home",
    "insert", "left", "pagedown", "pageup", "right", "space", "tab",
    "up",
}


def normalize_shelf_toggle_shortcut(value):
    """Return a supported shortcut in a stable, lower-case representation."""
    if not isinstance(value, str):
        return DEFAULT_SHELF_TOGGLE_SHORTCUT

    tokens = []
    for raw_token in value.split("+"):
        token = raw_token.strip().casefold()
        token = _MODIFIER_ALIASES.get(token, token)
        if not token or token in tokens:
            continue
        tokens.append(token)

    modifiers = {token for token in tokens if token in _MODIFIER_ORDER}
    keys = [token for token in tokens if token not in _MODIFIER_ORDER]
    if len(keys) > 1 or any(not _valid_key_name(key) for key in keys):
        return DEFAULT_SHELF_TOGGLE_SHORTCUT
    if keys and not modifiers:
        return DEFAULT_SHELF_TOGGLE_SHORTCUT
    if not keys and modifiers != {"ctrl", "win"}:
        return DEFAULT_SHELF_TOGGLE_SHORTCUT

    ordered = [modifier for modifier in _MODIFIER_ORDER if modifier in modifiers]
    return "+".join((*ordered, *keys))


def format_shelf_toggle_shortcut(value):
    shortcut = normalize_shelf_toggle_shortcut(value)
    names = {"ctrl": "Ctrl", "alt": "Alt", "shift": "Shift", "win": "Win"}
    return " + ".join(names.get(token, _display_key(token)) for token in shortcut.split("+"))


def shelf_toggle_key_vk(value):
    """Return the Windows virtual key for the non-modifier key, if present."""
    shortcut = normalize_shelf_toggle_shortcut(value)
    tokens = shortcut.split("+")
    key_tokens = [token for token in tokens if token not in _MODIFIER_ORDER]
    if not key_tokens:
        return None
    key = key_tokens[0]
    if len(key) == 1 and key.isascii() and key.isalnum():
        return ord(key.upper())
    if re.fullmatch(r"f(?:[1-9]|1[0-9]|2[0-4])", key):
        return 0x70 + int(key[1:]) - 1
    return {
        "backspace": 0x08,
        "tab": 0x09,
        "enter": 0x0D,
        "escape": 0x1B,
        "space": 0x20,
        "pageup": 0x21,
        "pagedown": 0x22,
        "end": 0x23,
        "home": 0x24,
        "left": 0x25,
        "up": 0x26,
        "right": 0x27,
        "down": 0x28,
        "insert": 0x2D,
        "delete": 0x2E,
    }.get(key)


def _valid_key_name(key):
    if len(key) == 1 and key.isascii() and key.isalnum():
        return True
    return key in _SPECIAL_KEYS or bool(re.fullmatch(r"f(?:[1-9]|1[0-9]|2[0-4])", key))


def _display_key(key):
    if key.startswith("f") and key[1:].isdigit():
        return key.upper()
    return key.title()
