import json

LOG_FILE = "/home/telemetry/debian-telemetry/telemetry.log"
ALERT_FILE = "/home/telemetry/debian-telemetry/alerts.log"

CPU_ALERT_THRESHOLD = 90
BATTERY_ALERT_THRESHOLD = 50


def log_metrics(metrics):
    """
    Logs telemetry metrics as JSON and checks for alerts.
    """

    # Write metrics to telemetry.log
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(metrics) + "\n")

    check_alerts(metrics)


def check_alerts(metrics):
    alerts = []

    # CPU alert
    if metrics["cpu"] > CPU_ALERT_THRESHOLD:
        alerts.append({
            "event_type": "alert",
            "severity": "high",
            "reason": "cpu_threshold_exceeded",
            "value": metrics["cpu"],
            "timestamp": metrics["timestamp"]
        })

    # Battery alert
    if metrics["battery"] is not None and metrics["battery"] < BATTERY_ALERT_THRESHOLD:
        alerts.append({
            "event_type": "alert",
            "severity": "medium",
            "reason": "battery_low",
            "value": metrics["battery"],
            "timestamp": metrics["timestamp"]
        })

    # Network alert
    network = metrics.get("network", {})
    interfaces = network.get("interfaces_up", [])
    ip_address = network.get("ip_address")

    active_non_loopback = [i for i in interfaces if i != "lo"]

    if not active_non_loopback or not ip_address or ip_address.startswith("127."):
        alerts.append({
            "event_type": "alert",
            "severity": "high",
            "reason": "network_down",
            "value": {
                "interfaces_up": interfaces,
                "ip_address": ip_address
            },
            "timestamp": metrics["timestamp"]
        })

    # Write alerts
    for alert in alerts:
        with open(ALERT_FILE, "a") as f:
            f.write(json.dumps(alert) + "\n")

        print("ALERT:", alert)

