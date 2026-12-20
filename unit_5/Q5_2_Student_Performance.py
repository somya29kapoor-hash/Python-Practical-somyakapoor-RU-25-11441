# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Student Dataset (20 Students)
data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Python": [90, 85, 78, 65, 95, 88, 72, 60, 80, 92,
               75, 68, 89, 55, 94, 82, 70, 86, 77, 91],
    "Java": [85, 80, 75, 60, 90, 82, 70, 55, 78, 88,
             72, 65, 85, 50, 92, 80, 68, 84, 73, 89],
    "Maths": [88, 82, 70, 58, 92, 85, 68, 52, 75, 90,
              70, 62, 87, 48, 95, 78, 65, 80, 72, 86],
    "DBMS": [92, 88, 80, 70, 96, 90, 75, 65, 82, 94,
             78, 72, 91, 55, 98, 85, 73, 88, 79, 93],
    "AI": [95, 90, 82, 68, 98, 92, 78, 62, 85, 96,
           80, 70, 93, 52, 99, 88, 75, 91, 81, 95]
}

df = pd.DataFrame(data)

# Calculate Total and Percentage
subjects = ["Python", "Java", "Maths", "DBMS", "AI"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Assign Grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("Student Performance Report:")
print(df)

# Subject Averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade Distribution
grades = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values,
               label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(grades, labels=grades.index, autopct="%1.1f%%",
        explode=[0.1, 0, 0, 0, 0],
        startangle=90)

plt.title("Student Grade Distribution")
plt.legend(grades.index)
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6,
         edgecolor="black", label="Students")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# Save Student Report
df.to_csv("student_report.csv", index=False)

print("\nAll three charts saved successfully!")
print("Student report saved successfully!")