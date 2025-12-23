from detector.log_parser import parse_logs
from detector.threat_rules import detect_bruteforce
from detector.alert_engine import generate_alert

# Read authentication logs
events = parse_logs("logs/auth.log")

# Detect brute-force attacks
alerts = detect_bruteforce(events)

# Generate alerts
for alert in alerts:
    generate_alert(alert)
