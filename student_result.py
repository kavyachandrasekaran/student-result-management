# Student Result Management System with Rank Prediction
# Roll Number: Alphanumeric
# Subjects: 5

students = []

print("Student Result Management System")

# Number of students
n = int(input("How many students? "))

# Input student details
for s in range(1, n + 1):
    print(f"\nEnter details for student {s}")

    roll = input("Enter roll number (alphanumeric): ")
    name = input("Enter student name: ")

    # Input marks for 5 subjects
    marks = []
    for i in range(1, 6):
        mark = int(input(f"Enter mark {i}: "))
        marks.append(mark)

    # Calculate total and average
    total = sum(marks)
    average = total / 5

    # Grade calculation
    if average >= 90:
        grade = "A+"
    elif average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    # Store student data
    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "average": round(average, 2),
        "grade": grade
    }

    students.append(student)

# Sort students by total marks (highest first)
students.sort(key=lambda x: x["total"], reverse=True)

# Assign rank
rank = 1
for student in students:
    student["rank"] = rank
    rank += 1

# Display final results
print("\n===== FINAL STUDENT RESULTS WITH RANK =====")

for student in students:
    print("\n----------------------------------------")
    print("Roll Number :", student["roll"])
    print("Name        :", student["name"])
    print("Marks       :", student["marks"])
    print("Total       :", student["total"])
    print("Average     :", student["average"])
    print("Grade       :", student["grade"])
    print("Rank        :", student["rank"])
