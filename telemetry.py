"""Generate illustrative drone telemetry for the dashboard."""

import random


def generate_telemetry(scenario="Normal flight"):
    """Return one simulated telemetry reading.

    Scenarios deliberately inject abnormal values so safety rules can be tested.
    Coordinates are illustrative and are not a live GPS position.
    """
    reading = {
        "battery": random.randint(65, 100),
        "altitude_m": round(random.uniform(5, 80), 1),
        "gps_status": "Connected",
        "signal_strength": random.randint(65, 100),
        "flight_mode": random.choice(["STABILIZE", "ALT_HOLD", "AUTO"]),
        "latitude": round(23.0225 + random.uniform(-0.002, 0.002), 6),
        "longitude": round(72.5714 + random.uniform(-0.002, 0.002), 6),
    }

    if scenario == "Low battery":
        reading["battery"] = random.randint(5, 19)
    elif scenario == "GPS signal loss":
        reading["gps_status"] = "Lost"
    elif scenario == "Communication loss":
        reading["signal_strength"] = random.randint(0, 9)
    elif scenario == "High altitude":
        reading["altitude_m"] = round(random.uniform(125, 160), 1)
    elif scenario == "Multiple faults":
        reading.update({
            "battery": 12,
            "gps_status": "Lost",
            "signal_strength": 4,
            "altitude_m": 145.0,
        })

    return reading
