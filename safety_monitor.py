"""Rule-based demonstration checks for simulated drone telemetry."""

DEFAULT_THRESHOLDS = {
    "low_battery_percent": 20,
    "critical_battery_percent": 10,
    "minimum_signal_percent": 15,
    "maximum_demo_altitude_m": 120,
}


def evaluate_safety(telemetry, thresholds=None):
    """Return a list of human-readable alerts for one telemetry reading."""
    limits = DEFAULT_THRESHOLDS.copy()
    if thresholds:
        limits.update(thresholds)

    alerts = []

    battery = telemetry.get("battery")
    if battery is not None:
        if battery <= limits["critical_battery_percent"]:
            alerts.append(
                "CRITICAL: Battery is at or below "
                f'{limits["critical_battery_percent"]}%.'
            )
        elif battery <= limits["low_battery_percent"]:
            alerts.append(
                f'WARNING: Battery is low ({battery}%).'
            )

    if telemetry.get("gps_status") != "Connected":
        alerts.append(
            "WARNING: GPS is unavailable. Position-dependent functions may be affected."
        )

    signal = telemetry.get("signal_strength")
    if signal is not None and signal < limits["minimum_signal_percent"]:
        alerts.append(
            f"WARNING: Communication signal is weak ({signal}%)."
        )

    altitude = telemetry.get("altitude_m")
    if altitude is not None and altitude > limits["maximum_demo_altitude_m"]:
        alerts.append(
            "WARNING: Altitude exceeds the configured demonstration threshold "
            f'({altitude} m).'
        )

    return alerts
