# km_wachter.py
# KM-Waechter decides when a Vossberg Mobility car needs a service.
# Written in 2013. Cleaned up with IBM Bob.

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


def wear_percent(km_since_service: float, interval: float) -> float:
    """Return how many percent of the service interval have been used up."""
    return (km_since_service / interval) * 100


def needs_service(car: dict) -> bool:
    """Return True when a car has used 80 % or more of its service interval.

    When last_service_km is absent the car's position within the current
    interval is unknown; we default last to the current odometer so that
    km_since = 0 and we do NOT flag the car.
    """
    last = car.get("last_service_km", car["odometer"])
    km_since = car["odometer"] - last
    pct = wear_percent(km_since, SERVICE_INTERVAL_KM)
    return pct >= WARN_AT_PERCENT


def check_fleet(fleet: list[dict]) -> list:
    """Flag every car that needs a service and return their ids."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
