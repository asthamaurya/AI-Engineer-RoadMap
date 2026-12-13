# Day 2 - NetScaler Log Parser

logs = [
    "2026-11-05 10:30:15 | NETSCALER-01 | ERROR | CPU usage exceeded threshold",
    "2026-11-05 10:31:20 | NETSCALER-02 | INFO | Health check successful",
    "2026-11-05 10:32:45 | NETSCALER-03 | WARNING | Memory utilization is high",
    "2026-11-05 10:33:10 | NETSCALER-01 | CRITICAL | Application VIP is DOWN"
]

for log in logs:

    fields = log.split("|")

    timestamp = fields[0].strip()
    server = fields[1].strip()
    severity = fields[2].strip()
    message = fields[3].strip()

    print("field = " ,fields)
    print(f"Timestamp: {timestamp}")
    print(f"Server: {server}")
    print(f"Severity: {severity}")
    print(f"Message: {message}")
    print("-" * 50)

