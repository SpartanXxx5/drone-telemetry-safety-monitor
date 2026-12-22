import time
from datetime import datetime

import pandas as pd
import streamlit as st

from safety_monitor import evaluate_safety
from telemetry import generate_telemetry

st.set_page_config(
    page_title="Drone Telemetry & Flight Safety Monitor",
    page_icon="",
    layout="wide",
)

st.title(" Drone Telemetry & Flight Safety Monitor")
st.caption("Educational software simulation • No physical drone connection")

st.info(
    "This dashboard uses simulated telemetry. It is a learning prototype, "
    "not a certified flight-control or safety system."
)

DEFAULTS = {
    "history": [],
    "last_update": None,
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, list) else value

with st.sidebar:
    st.header("Simulation controls")
    scenario = st.selectbox(
        "Telemetry scenario",
        [
            "Normal flight",
            "Low battery",
            "GPS signal loss",
            "Communication loss",
            "High altitude",
            "Multiple faults",
        ],
        help="Choose a scenario to simulate different flight conditions.",
    )
    st.markdown("---")
    if st.button("▶ Generate telemetry", use_container_width=True):
        record = generate_telemetry(scenario)
        record["timestamp"] = datetime.now().isoformat(timespec="seconds")
        alerts = evaluate_safety(record)
        record["alerts"] = alerts
        st.session_state.history.append(record)
        st.session_state.last_update = record["timestamp"]

    if st.button("Clear flight history", use_container_width=True):
        st.session_state.history = []
        st.session_state.last_update = None

    st.markdown("---")
    st.caption("Tip: generate several readings under different scenarios to build a flight log.")

if not st.session_state.history:
    st.session_state.history.append({
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "battery": 96,
        "altitude_m": 12.0,
        "gps_status": "Connected",
        "signal_strength": 95,
        "flight_mode": "STABILIZE",
        "latitude": 23.0225,
        "longitude": 72.5714,
        "alerts": [],
    })

latest = st.session_state.history[-1]
alerts = latest["alerts"]

# Status banner
if alerts:
    st.warning(f"{len(alerts)} safety alert(s) in the latest reading")
else:
    st.success("No safety issues detected in the latest reading")

# Metric cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Battery", f'{latest["battery"]}%', delta=None)
c2.metric("Altitude", f'{latest["altitude_m"]:.1f} m')
c3.metric("GPS", latest["gps_status"])
c4.metric("Signal strength", f'{latest["signal_strength"]}%')

left, right = st.columns([1.15, 1])

with left:
    st.subheader("Flight telemetry")
    telemetry_view = pd.DataFrame(
        [
            ("Flight mode", latest["flight_mode"]),
            ("Latitude", f'{latest["latitude"]:.5f}'),
            ("Longitude", f'{latest["longitude"]:.5f}'),
            ("Last update", latest["timestamp"]),
        ],
        columns=["Parameter", "Current value"],
    )
    st.dataframe(telemetry_view, use_container_width=True, hide_index=True)

    st.subheader("Safety assessment")
    if alerts:
        for alert in alerts:
            st.error(alert)
    else:
        st.success("All monitored values are within configured demonstration limits.")

with right:
    st.subheader("Battery and signal history")
    history_df = pd.DataFrame(st.session_state.history)
    chart_df = history_df[["battery", "signal_strength"]].copy()
    chart_df.index = range(1, len(chart_df) + 1)
    st.line_chart(chart_df, y=["battery", "signal_strength"], height=260)
    st.caption("Each point represents one generated telemetry reading.")

st.subheader("Flight event log")
log_rows = []
for item in reversed(st.session_state.history):
    log_rows.append({
        "Timestamp": item["timestamp"],
        "Battery": f'{item["battery"]}%',
        "Altitude": f'{item["altitude_m"]:.1f} m',
        "GPS": item["gps_status"],
        "Signal": f'{item["signal_strength"]}%',
        "Alerts": " | ".join(item["alerts"]) if item["alerts"] else "None",
    })
log_df = pd.DataFrame(log_rows)
st.dataframe(log_df, use_container_width=True, hide_index=True)

csv_data = pd.DataFrame(st.session_state.history).drop(columns=["alerts"]).to_csv(index=False)
st.download_button(
    "⬇ Download telemetry CSV",
    data=csv_data,
    file_name="drone_telemetry_log.csv",
    mime="text/csv",
)

st.markdown("---")
st.caption(
    "Prototype limitations: telemetry is randomly simulated; GPS coordinates are illustrative; "
    "alerts are rule-based demonstrations and do not command a real aircraft."
)
