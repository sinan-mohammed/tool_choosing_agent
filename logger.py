import json
import datetime

LOG_FILE = "logs/decision_log.json"

def log_decision(data):
    data["timestamp"] = str(datetime.datetime.now())

    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(data)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)
