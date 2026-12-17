
# Day 3 - Infrastructure Log Analyzer

logs = [
    {
        "server": "NETSCALER-01",
        "severity": "ERROR",
        "message": "CPU usage exceeded threshold"
    },
    {
        "server": "NETSCALER-02",
        "severity": "INFO",
        "message": "Health check successful"
    },
    {
        "server": "NETSCALER-03",
        "severity": "WARNING",
        "message": "Memory utilization is high"
    },
    {
        "server": "NETSCALER-01",
        "severity": "CRITICAL",
        "message": "Application VIP is DOWN"
    },
    {
        "server": "NETSCALER-02",
        "severity": "ERROR",
        "message": "Connection timeout detected"
    }
]

# Display all logs
for log in logs:
    print(f"Server: {log['server']}")
    print(f"Severity: {log['severity']}")
    print(f"Message: {log['message']}")
    print("-" * 40)

# Count severity occurrences
severity_count = {}

for log in logs:
    severity = log["severity"]

    if severity in severity_count:
        severity_count[severity] += 1
    else:
        severity_count[severity] = 1

print("\nSeverity Summary:")

for severity, count in severity_count.items():
    print(f"{severity}: {count}")

# Find unique servers
unique_servers = set()

for log in logs:
    unique_servers.add(log["server"])

print("\nUnique servers:", unique_servers)
