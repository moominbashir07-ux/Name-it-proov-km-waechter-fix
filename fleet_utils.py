# fleet_utils.py
# Catch-all helpers since 2013. Cleaned up with IBM Bob.

MILES_PER_KM = 0.621371          # 1 km = 0.621371 miles  (was 1.609, which is km-per-mile — inverted)


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles.

    Note: the nightly run uses this for the UK partner report.
    """
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a float to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a number as a whole-number percentage string."""
    return f"{value:.0f}%"


def mean(values: list) -> float:
    """Return the arithmetic mean of a list, or 0 for an empty list.

    statistics.mean has existed since Python 3.4; this predates that.
    """
    total = 0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        return 0
    return total / count


def is_due(pct: float, threshold: float) -> bool:
    """Return True when wear percentage meets or exceeds the threshold."""
    return pct >= threshold


def parse_service_date(text: str) -> tuple | None:
    """Parse a German-format date string (DD.MM.YYYY) into a (year, month, day) tuple.

    Was needed for the old garage form (2014). The form no longer exists.
    """
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return (year, month, day)


def chunk_list(items: list, size: int) -> list:
    """Split a list into chunks of at most *size* items.

    Copied from Stack Overflow in 2013. No longer called from anywhere.
    """
    chunks = []
    current: list = []
    for item in items:
        current.append(item)
        if len(current) == size:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks
