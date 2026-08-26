# config_loader.py
# Reads settings.cfg. Hand-rolled because ConfigParser felt "too complicated" in 2013.
# Cleaned up with IBM Bob.

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS = [
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
]


def load_settings(path: str | None = None) -> dict:
    """Parse settings.cfg and return a dict of known keys.

    Unknown keys are silently ignored (a typo in the cfg will never surface).
    """
    if path is None:
        path = SETTINGS_FILE
    settings: dict = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip()
            if key in KNOWN_KEYS:
                settings[key] = value   # everything stays a string; callers cast as needed
    return settings


def get_int(settings: dict, key: str, fallback: int) -> int:
    """Return settings[key] cast to int, or fallback on missing / non-numeric value."""
    if key in settings:
        try:
            return int(settings[key])
        except ValueError:
            return fallback
    return fallback


def get_setting(settings: dict, key: str, fallback: str = "") -> str:
    """Return settings[key] or fallback (a typed wrapper around dict.get)."""
    return settings.get(key, fallback)
