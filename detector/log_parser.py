import re

def parse_logs(log_file):
    events = []

    with open(log_file, "r") as file:
        for line in file:
            if "Failed password" in line:
                ip = re.findall(r'\d+\.\d+\.\d+\.\d+', line)
                if ip:
                    events.append({
                        "type": "FAILED_LOGIN",
                        "ip": ip[0]
                    })

    return events
