# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean
from collections import defaultdict

# Sample student dataset
students = [
    [1, "Somya", "CSE", 92, "Pass"],
    [2, "Rahul", "IT", 75, "Pass"],
    [3, "Priya", "CSE", 85, "Pass"],
    [4, "Aman", "AI", 55, "Fail"],
    [5, "Riya", "IT", 88, "Pass"],
    [6, "Karan", "AI", 67, "Pass"],
    [7, "Neha", "CSE", 78, "Pass"],
    [8, "Arjun", "IT", 45, "Fail"],
    [9, "Simran", "AI", 95, "Pass"],
    [10, "Rohan", "CSE", 60, "Pass"]
]

fields = ["ID", "Name", "Branch", "Score", "Status"]

# Create CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(fields)
    writer.writerows(students)

# Read CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Convert numeric values
for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = float(record["Score"])

# Group records by branch
groups = defaultdict(list)

for record in records:
    groups[record["Branch"]].append(record["Score"])

print("========== SUMMARY STATISTICS ==========")

for branch, scores in groups.items():
    print(f"\nBranch: {branch}")
    print("Mean:", mean(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))
    print("Count:", len(scores))

# Filter students scoring 60 or above
filtered = [s for s in records if s["Score"] >= 60]

print("\n========== FILTERED STUDENTS ==========")

for student in filtered:
    print(student)

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    item = ET.SubElement(root, "Student")

    for key, value in student.items():
        ET.SubElement(item, key).text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="unicode", xml_declaration=True)

# Export HTML
html = """
<html>
<head>
<title>Student Report</title>
<style>
table {border-collapse: collapse; width: 70%;}
th, td {border: 1px solid black; padding: 10px;}
th {background-color: lightblue;}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th></tr>
"""

for s in filtered:
    html += "<tr>" + "".join(
        f"<td>{s[key]}</td>" for key in fields
    ) + "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as file:
    file.write(html)

print("\nCSV, JSON, XML and HTML files created successfully!")
