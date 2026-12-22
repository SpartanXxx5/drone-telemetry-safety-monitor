# Drone Telemetry & Flight Safety Monitor

A Python + Streamlit educational prototype that simulates drone telemetry and applies simple rule-based checks to identify potentially unsafe readings.

> **Important:** This project is a software simulation. It does not connect to a real drone, flight controller, GPS receiver, or telemetry radio. It is not a certified aviation safety system and must not be used to make real flight decisions.

## Features

- Simulated battery, altitude, GPS status, communication signal, flight mode and illustrative coordinates.
- Selectable normal and fault-injection scenarios.
- Rule-based detection of low/critical battery, GPS loss, weak communication signal and excessive demonstration altitude.
- Latest-reading status indicators and a flight event log.
- Battery and signal history chart.
- CSV export of generated telemetry.
- Unit tests for the safety-monitoring rules.

## Project structure

```text
.
├── app.py
├── telemetry.py
├── safety_monitor.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
└── tests/
    └── test_safety_monitor.py
```

## Requirements

- Python 3.10 or newer
- pip
- A web browser

## Run locally (Linux)

```bash
git clone https://github.com/YOUR-USERNAME/drone-telemetry-safety-monitor.git
cd drone-telemetry-safety-monitor

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt

streamlit run app.py
```

Streamlit normally opens the dashboard at `http://localhost:8501`.

## Run tests

From the project root, with the virtual environment activated:

```bash
python -m unittest discover -s tests -v
```

The tests cover normal telemetry, low battery, critical battery, GPS loss, weak signal and excessive altitude.

## Demonstration scenarios

Use the sidebar to select a scenario, then click **Generate telemetry**.

| Scenario | Expected behaviour |
|---|---|
| Normal flight | No safety alerts under default thresholds |
| Low battery | Low-battery warning |
| GPS signal loss | GPS unavailable warning |
| Communication loss | Weak-signal warning |
| High altitude | Demonstration altitude warning |
| Multiple faults | Several alerts in one reading |

## Safety rules used

Default demonstration thresholds:

- Low battery: 20% or below
- Critical battery: 10% or below
- Weak communication signal: below 15%
- High altitude: above 120 metres

These values are illustrative software thresholds, not universal drone operating limits. Real limits and failsafe behaviour depend on aircraft design, local regulations, firmware configuration, operating environment and manufacturer guidance.

## How it works

1. `telemetry.py` creates a simulated telemetry dictionary.
2. `safety_monitor.py` checks the reading against configured thresholds.
3. `app.py` displays metrics, alerts, charts and event history.
4. The dashboard can export the generated telemetry as CSV.

## Current limitations and future improvements

- Replace simulated values with a validated MAVLink telemetry source in a controlled test environment.
- Add timestamped sensor streams and configurable alert thresholds.
- Add structured logging and persistent storage.
- Add tests for malformed or missing telemetry fields.
- Explore integration with a flight simulator before any hardware integration.

## Author

**Vaheed Ashraf**

A self-learning project exploring Python, telemetry monitoring, rule-based fault detection and drone flight-safety concepts.

## Screenshots

### Normal flight monitoring
![Normal flight dashboard](screenshots/01-normal-flight.png)

### Multiple fault detection
![Multiple faults dashboard](screenshots/02-multiple-faults.png)

### Automated test results
![Unit test results](screenshots/03-unit-tests.png)
