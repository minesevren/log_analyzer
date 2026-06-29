import random
from datetime import datetime, timedelta

users = [
    "admin",
    "john",
    "alice",
    "root",
    "guest",
    "developer",
    "testuser"
]

ips = [
    "192.168.1.10",
    "192.168.1.15",
    "10.0.0.5",
    "10.0.0.15",
    "172.16.0.3",
    "172.16.0.5",
    "192.168.1.20"
]

events = [
    ("INFO", "Login Success"),
    ("INFO", "Login Failed"),
    ("INFO", "Login Failed"),
    ("INFO", "Login Failed"),
    ("INFO", "Login Failed"),
    ("WARNING", "Disk Usage High"),
    ("WARNING", "Memory Usage High"),
    ("ERROR", "Database Error"),
    ("ERROR", "File Not Found"),
    ("CRITICAL", "Server Down")
]

start_time = datetime.now()

with open("sample.log", "w") as file:

    for i in range(1000):

        current = start_time + timedelta(seconds=i * random.randint(1, 5))

        level, message = random.choice(events)

        user = random.choice(users)

        ip = random.choice(ips)

        log = (
            f"{current.strftime('%Y-%m-%d %H:%M:%S')} "
            f"{level} "
            f"User={user} "
            f"IP={ip} "
            f"{message}"
        )

        file.write(log + "\n")

print("sample.log başarıyla oluşturuldu.")