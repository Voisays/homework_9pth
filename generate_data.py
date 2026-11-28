import json
import random

signatures = ["SQL Injection", "XSS", "Port Scan", "Brute Force", "Malware Download"]
events = []

for i in range(100):
    event = {
        "id": i + 1,
        "signature": random.choice(signatures),
        "src_ip": f"192.168.1.{random.randint(1, 255)}"
    }
    events.append(event)

with open('events.json', 'w') as f:
    json.dump(events, f, indent=4)

print("Файл events.json создан!")
