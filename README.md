# log_analyzer
A Python-based log analysis tool that parses log files and generates a structured security report.

## Features

- Analyze log files automatically
- Count failed login attempts
- Count warning events
- Count error events
- Count critical events
- Identify the Top 10 IP addresses
- Detect the most active user
- Detect suspicious IP addresses based on failed login attempts
- Classify suspicious IPs into LOW, MEDIUM, and HIGH risk levels
- Generate a JSON report
- Display a security summary in the terminal

---

## Project Structure

```text
Log-Analyzer/
│
├── log_generator.py
├── log_analyzer.py
├── sample.log
├── report.json
├── README.md
```

---

## Requirements

- Python 3.x

This project uses only Python standard libraries:

- re
- json
- collections
- datetime

No external dependencies are required.

---

## How to Run

### 1. Generate a Sample Log File

```bash
python log_generator.py
```

This creates a sample log file named `sample.log`.

### 2. Analyze the Log File

```bash
python log_analyzer.py
```

The analyzer processes the log file and generates:

- A security summary in the terminal
- A JSON report (`report.json`)

---

## Risk Classification

| Failed Login Attempts | Risk Level |
|-----------------------|------------|
| 5 - 9                 | LOW        |
| 10 - 19               | MEDIUM     |
| 20+                   | HIGH       |

---

## JSON Report Structure

The generated report contains:

- Analysis information
- Summary statistics
- Top 10 IP addresses
- Most active user
- Risk summary
- Suspicious IP addresses

---

## Example Terminal Output

```text
============================================================
                    SECURITY REPORT
============================================================

Total Logs      : 1000
Failed Logins   : 387
Warnings        : 194
Errors          : 201
Critical        : 95

Top 10 IP Addresses

192.168.1.10      164
10.0.0.15         152
172.16.0.5        141

Most Active User

admin (182 activities)

Suspicious IP Addresses

192.168.1.10      HIGH     (38 Failed Logins)
10.0.0.15         MEDIUM   (16 Failed Logins)
172.16.0.5        LOW      (7 Failed Logins)

Risk Summary

HIGH   : 2
MEDIUM : 3
LOW    : 1
```

---

## Future Improvements

- HTML dashboard
- CSS styling
- Data visualization
- PDF report generation
- Real-time log monitoring
- Command-line argument support

---

## License

This project was developed for educational and portfolio purposes.
