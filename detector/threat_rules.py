from collections import Counter

def detect_bruteforce(events):
    alerts = []
    ip_count = Counter()

    for event in events:
        if event["type"] == "FAILED_LOGIN":
            ip_count[event["ip"]] += 1

    for ip, count in ip_count.items():
        if count >= 3:
            alerts.append({
                "alert": "BRUTE FORCE ATTACK",
                "ip": ip,
                "attempts": count
            })

    return alerts
