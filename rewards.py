
import json
import os
from datetime import datetime, timezone

FILE = "rewards-log.json"

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        data = json.load(f)
else:
    data = {
        "points": 0,
        "history": []
    }

today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

if not any(x["date"] == today for x in data["history"]):
    data["history"].append({
        "date": today,
        "status": "Daily check completed"
    })

data["last_run"] = today

with open(FILE, "w") as f:
    json.dump(data, f, indent=2)

print("Rewards Tracker ejecutado correctamente")
print("Puntos registrados:", data["points"])
print("Última ejecución:", today)
