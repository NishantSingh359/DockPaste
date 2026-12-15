"""Discover installed Windows apps that can be excluded from clipboard history."""

import os
import re

try:
    import winreg
except ImportError:
    winreg = None


_UNINSTALL_KEYS = (
    r"Software\Microsoft\Windows\CurrentVersion\Uninstall",
    r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall",
)
_APP_PATHS_KEY = r"Software\Microsoft\Windows\CurrentVersion\App Paths"


def _executable_path(value):
    if not isinstance(value, str):
        return None
    value = os.path.expandvars(value.strip())
    quoted = re.search(r'"([^"\r\n]+\.exe)"', value, re.IGNORECASE)
    match = quoted or re.search(
        r"^(.+?\.exe)(?:,\s*-?\d+)?(?:\s|$)", value, re.IGNORECASE
    )
    if not match:
        return None
    path = match.group(1).strip()
    return path if path.lower().endswith(".exe") else None


def _executable_name(value):
    path = _executable_path(value)
    return os.path.basename(path).strip() if path else None


def _read_value(key, name, default=None):
    try:
        return winreg.QueryValueEx(key, name)[0]
    except OSError:
        return default


def discover_installed_apps():
    """Return searchable app records with the process executable to exclude.

    The uninstall registry provides friendly installed-app names; App Paths
    adds applications that register a launchable executable but no uninstall
    display entry. Apps without a usable executable icon/path are omitted since
    they cannot be matched reliably to the process that owns the clipboard.
    """
    if winreg is None:
        return []

    apps_by_executable = {}
    roots = (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE)
    access_modes = [winreg.KEY_READ]
    if hasattr(winreg, "KEY_WOW64_64KEY"):
        access_modes.append(winreg.KEY_READ | winreg.KEY_WOW64_64KEY)
    if hasattr(winreg, "KEY_WOW64_32KEY"):
        access_modes.append(winreg.KEY_READ | winreg.KEY_WOW64_32KEY)

    for root in roots:
        for key_path in _UNINSTALL_KEYS:
            for access in access_modes:
                try:
                    parent = winreg.OpenKey(root, key_path, 0, access)
                except OSError:
                    continue
                try:
                    index = 0
                    while True:
                        try:
                            subkey_name = winreg.EnumKey(parent, index)
                        except OSError:
                            break
                        index += 1
                        try:
                            subkey = winreg.OpenKey(parent, subkey_name, 0, access)
                        except OSError:
                            continue
                        try:
                            display_name = _read_value(subkey, "DisplayName")
                            display_icon = _read_value(subkey, "DisplayIcon")
                            executable = _executable_name(display_icon)
                            icon_path = _executable_path(display_icon)
                        finally:
                            winreg.CloseKey(subkey)
                        if display_name and executable:
                            apps_by_executable.setdefault(
                                executable.casefold(),
                                {
                                    "name": str(display_name).strip(),
                                    "executable": executable,
                                    "icon_path": icon_path,
                                },
                            )
                finally:
                    winreg.CloseKey(parent)

        for access in access_modes:
            try:
                parent = winreg.OpenKey(root, _APP_PATHS_KEY, 0, access)
            except OSError:
                continue
            try:
                index = 0
                while True:
                    try:
                        subkey_name = winreg.EnumKey(parent, index)
                    except OSError:
                        break
                    index += 1
                    executable = _executable_name(subkey_name)
                    if not executable:
                        continue
                    try:
                        subkey = winreg.OpenKey(parent, subkey_name, 0, access)
                    except OSError:
                        continue
                    try:
                        target_path = _read_value(subkey, None)
                        target = _executable_name(target_path)
                        icon_path = _executable_path(target_path)
                    finally:
                        winreg.CloseKey(subkey)
                    if target:
                        apps_by_executable.setdefault(
                            target.casefold(),
                            {
                                "name": os.path.splitext(subkey_name)[0],
                                "executable": target,
                                "icon_path": icon_path,
                            },
                        )
            finally:
                winreg.CloseKey(parent)

    return sorted(
        apps_by_executable.values(),
        key=lambda app: (app["name"].casefold(), app["executable"].casefold()),
    )
