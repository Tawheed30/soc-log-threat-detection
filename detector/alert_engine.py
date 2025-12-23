from datetime import datetime

def generate_alert(alert, log_file="logs/alerts.log"):
    message = (
        f"[{datetime.now()}] ALERT: {alert['alert']} | "
        f"IP: {alert['ip']} | Attempts: {alert['attempts']}\n"
    )

    print(message)
    with open(log_file, "a") as f:
        f.write(message)
