def add_waypoint(
    drone_id: str,
    point: str | None,
    route: list[str] | None = None,
) -> list[str]:
    if route is None:
        route = []
    if point is not None:
        route.append(f"{drone_id}:{point}")
    return route


def _select_low_battery_mode(payload_kg: float) -> str:
    if payload_kg >= 2:
        return "DROP_CARGO_AND_RETURN"
    return "RETURN_TO_BASE"


def _select_rain_mode(payload_kg: float) -> str:
    if payload_kg >= 3:
        return "HOLD_POSITION"
    return "ECO_FLIGHT"


def _select_normal_flight_mode(payload_kg: float) -> str:
    if payload_kg >= 5:
        return "HEAVY_LIFT"
    if payload_kg >= 3:
        return "HOLD_POSITION"
    return "STANDARD"


def select_drone_mode(
    battery: int,
    payload_kg: float,
    is_raining: bool,
    emergency: bool,
) -> str:
    if emergency:
        return "LAND_IMMEDIATELY"
    if battery < 15:
        return _select_low_battery_mode(payload_kg)
    if is_raining:
        return _select_rain_mode(payload_kg)
    return _select_normal_flight_mode(payload_kg)
