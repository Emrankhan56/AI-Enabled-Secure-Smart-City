import json
import random
from datetime import datetime

ZONES = {
    "Zone A": ["Signal 1", "Signal 2"],
    "Zone B": ["Signal 3", "Signal 4"],
    "Zone C": ["Signal 5"]
}

def traffic_level(count):
    if count <= 30:
        return "Low"
    elif count <= 70:
        return "Medium"
    else:
        return "High"

traffic_data = {
    "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "zones": {}
}

for zone, signals in ZONES.items():
    traffic_data["zones"][zone] = {}
    for signal in signals:
        vehicles = random.randint(5, 100)
        traffic_data["zones"][zone][signal] = {
            "vehicles": vehicles,
            "level": traffic_level(vehicles)
        }

with open("traffic_data.json", "w") as f:
    json.dump(traffic_data, f, indent=4)

print("Traffic simulation data generated successfully")
