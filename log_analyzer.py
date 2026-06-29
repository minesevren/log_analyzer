import re
import json
from collections import Counter
from datetime import datetime

LOG_FILE = "sample.log"

ip_counter = Counter()
user_counter = Counter()
failed_ip_counter = Counter()

failed_logins = 0
warning_count = 0
error_count = 0
critical_count = 0
total_logs = 0

# Log dosyasını oku
with open(LOG_FILE, "r") as file:

    for line in file:

        total_logs += 1

        # IP adresini bul
        ip_match = re.search(r"IP=([\d\.]+)", line)

        if ip_match:
            ip = ip_match.group(1)
            ip_counter[ip] += 1

        # Kullanıcıyı bul
        user_match = re.search(r"User=(\w+)", line)

        if user_match:
            username = user_match.group(1)
            user_counter[username] += 1

        # Failed Login
        if "Login Failed" in line:
            failed_logins += 1

            if ip_match:
                failed_ip_counter[ip] += 1

        # Warning
        if "WARNING" in line:
            warning_count += 1

        # Error
        if "ERROR" in line:
            error_count += 1

        # Critical
        if "CRITICAL" in line:
            critical_count += 1

# En aktif kullanıcı
most_user, activity = user_counter.most_common(1)[0]

# Şüpheli IP'ler
suspicious_ips = []

high = 0
medium = 0
low = 0

for ip, count in failed_ip_counter.items():

    if count >= 20:
        risk = "HIGH"
        high += 1

    elif count >= 10:
        risk = "MEDIUM"
        medium += 1

    elif count >= 5:
        risk = "LOW"
        low += 1

    else:
        continue

    suspicious_ips.append({
        "ip": ip,
        "failed_logins": count,
        "risk": risk
    })

# JSON RAPORU

report = {

    "analysis_info": {

        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "log_file": LOG_FILE,
        "total_logs": total_logs

    },

    "summary": {

        "failed_logins": failed_logins,
        "warnings": warning_count,
        "errors": error_count,
        "critical": critical_count

    },

    "top_ips": [

        {
            "ip": ip,
            "count": count

        }

        for ip, count in ip_counter.most_common(10)

    ],

    "most_active_user": {

        "username": most_user,
        "activity_count": activity

    },

    "risk_summary": {

        "high": high,
        "medium": medium,
        "low": low

    },

    "suspicious_ips": suspicious_ips

}

# JSON dosyasına yaz

with open("report.json", "w") as json_file:

    json.dump(report, json_file, indent=4)

# Terminal çıktısı

print("=" * 60)
print("                SECURITY REPORT")
print("=" * 60)

print(f"Total Logs      : {total_logs}")
print(f"Failed Logins   : {failed_logins}")
print(f"Warnings        : {warning_count}")
print(f"Errors          : {error_count}")
print(f"Critical        : {critical_count}")

print("\nTop 10 IP Addresses")

for ip, count in ip_counter.most_common(10):
    print(f"{ip:<18} {count}")

print("\nMost Active User")
print(f"{most_user} ({activity} activities)")

print("\nSuspicious IP Addresses")

if suspicious_ips:

    for item in suspicious_ips:

        print(
            f"{item['ip']:<18} "
            f"{item['risk']:<7} "
            f"({item['failed_logins']} Failed Logins)"
        )

else:

    print("No suspicious IP detected.")

print("\nRisk Summary")
print(f"HIGH   : {high}")
print(f"MEDIUM : {medium}")
print(f"LOW    : {low}")

print("\nJSON report saved as report.json")

