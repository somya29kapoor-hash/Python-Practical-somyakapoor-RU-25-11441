# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 1
# Question Number: 1.3

# Immutable Student Gradebook Analytics
# Using Tuples, Packing, Unpacking, Nested Loops and Formatting

# Accept number of students
n = int(input("Enter the number of students: "))

students = ()

# Accept student details and store them as nested tuples
for i in range(n):
    print(f"\nEnter details for Student {i + 1}")

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")

    marks = ()

    for j in range(4):
        mark = float(input(f"Enter marks for Subject {j + 1}: "))
        marks += (mark,)

    # Tuple packing
    student = (roll_no, name, marks)
    students += (student,)

# Display student details and calculate results
print("\n========== STUDENT GRADE REPORT ==========")

results = ()

for student in students:

    # Tuple unpacking
    roll_no, name, marks = student
    m1, m2, m3, m4 = marks

    total = m1 + m2 + m3 + m4
    percentage = total / 4

    # Calculate letter grade
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    result = (roll_no, name, total, percentage, grade, marks)
    results += (result,)

    print(f"\nRoll Number : {roll_no}")
    print(f"Name        : {name}")
    print(f"Total Marks : {total:.2f}/400")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")

# Find class topper and lowest scorer
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n========== CLASS PERFORMANCE ==========")

print(f"Class Topper    : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest Scorer   : {lowest[1]} ({lowest[3]:.2f}%)")

# Calculate subject-wise averages
subject_totals = [0, 0, 0, 0]

for student in students:
    roll_no, name, marks = student

    for j in range(4):
        subject_totals[j] += marks[j]

print("\n========== SUBJECT-WISE AVERAGES ==========")

for j in range(4):
    average = subject_totals[j] / n
    print(f"Subject {j + 1} Average: {average:.2f}")

# Count students passing all subjects
passing_count = 0

for student in students:
    roll_no, name, marks = student

    if all(mark >= 40 for mark in marks):
        passing_count += 1

print("\n========== PASSING STATISTICS ==========")
print(f"Students Passing All Subjects: {passing_count}")

# Sort students according to percentage
ranked_students = tuple(
    sorted(results, key=lambda x: x[3], reverse=True)
)

# Create ranked tuple of student names
ranked_names = tuple(student[1] for student in ranked_students)

print("\n========== STUDENT RANKING ==========")

for rank, student in enumerate(ranked_students, start=1):
    print(f"{rank}. {student[1]} - {student[3]:.2f}%")

print("\nRanked Tuple of Student Names:")
print(ranked_names)

print("\n========== END OF REPORT ==========")