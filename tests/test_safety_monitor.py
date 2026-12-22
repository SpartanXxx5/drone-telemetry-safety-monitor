import unittest

from safety_monitor import evaluate_safety


class SafetyMonitorTests(unittest.TestCase):
    def test_normal_telemetry_has_no_alerts(self):
        sample = {
            "battery": 85,
            "altitude_m": 40,
            "gps_status": "Connected",
            "signal_strength": 80,
        }
        self.assertEqual(evaluate_safety(sample), [])

    def test_low_battery_is_detected(self):
        sample = {
            "battery": 15,
            "altitude_m": 40,
            "gps_status": "Connected",
            "signal_strength": 80,
        }
        alerts = evaluate_safety(sample)
        self.assertTrue(any("Battery is low" in alert for alert in alerts))

    def test_critical_battery_is_detected(self):
        sample = {
            "battery": 5,
            "altitude_m": 40,
            "gps_status": "Connected",
            "signal_strength": 80,
        }
        alerts = evaluate_safety(sample)
        self.assertTrue(any("CRITICAL" in alert for alert in alerts))

    def test_gps_loss_is_detected(self):
        sample = {
            "battery": 85,
            "altitude_m": 40,
            "gps_status": "Lost",
            "signal_strength": 80,
        }
        alerts = evaluate_safety(sample)
        self.assertTrue(any("GPS is unavailable" in alert for alert in alerts))

    def test_weak_signal_is_detected(self):
        sample = {
            "battery": 85,
            "altitude_m": 40,
            "gps_status": "Connected",
            "signal_strength": 5,
        }
        alerts = evaluate_safety(sample)
        self.assertTrue(any("Communication signal is weak" in alert for alert in alerts))

    def test_high_altitude_is_detected(self):
        sample = {
            "battery": 85,
            "altitude_m": 150,
            "gps_status": "Connected",
            "signal_strength": 80,
        }
        alerts = evaluate_safety(sample)
        self.assertTrue(any("Altitude exceeds" in alert for alert in alerts))


if __name__ == "__main__":
    unittest.main()
