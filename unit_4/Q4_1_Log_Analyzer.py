# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime
import re

# Generate sample server log (20 entries)
logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User logged in",
    "2026-12-01 09:10:00 WARNING High memory usage",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed",
    "2026-12-01 09:25:00 INFO User logged out",
    "2026-12-01 09:30:00 WARNING Disk space low",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Server running",
    "2026-12-01 09:45:00 INFO Request processed",
    "2026-12-01 09:50:00 WARNING Slow response",
    "2026-12-01 09:55:00 ERROR Network failure",
    "2026-12-01 10:00:00 INFO User logged in",
    "2026-12-01 10:05:00 INFO Server running",
    "2026-12-01 10:10:00 WARNING CPU usage high",
    "2026-12-01 10:15:00 ERROR Access denied",
    "2026-12-01 10:20:00 INFO Request processed",
    "2026-12-01 10:25:00 INFO Backup completed",
    "2026-12-01 10:30:00 WARNING Memory usage high",
    "2026-12-01 10:35:00 ERROR Server timeout"
]

# Write log file
with open("server.log", "w") as file:
    file.write("\n".join(logs))

# Read and analyze log file
with open("server.log", "r") as file:
    data = file.read()

lines = data.splitlines()
words = re.findall(r"\b\w+\b", data)

severity = Counter(
    re.search(r"\b(INFO|WARNING|ERROR)\b", line).group()
    for line in lines
)

top_words = Counter(
    word.lower() for word in words
    if word.lower() not in ["info", "warning", "error"]
).most_common(5)

# Generate report
report = f"""
========== SERVER LOG ANALYSIS ==========

Total Lines      : {len(lines)}
Total Words      : {len(words)}
Total Characters : {len(data)}

Severity Report:
INFO             : {severity['INFO']}
WARNING          : {severity['WARNING']}
ERROR            : {severity['ERROR']}

Top 5 Frequent Words:
{top_words}

Report Generated: {datetime.now()}
"""

print(report)

# Write report
with open("report.txt", "w") as file:
    file.write(report)

# Append execution timestamp
with open("audit.txt", "a") as file:
    file.write(f"Executed at: {datetime.now()}\n")

print("server.log created successfully.")
print("report.txt generated successfully.")
print("audit.txt updated successfully.")
