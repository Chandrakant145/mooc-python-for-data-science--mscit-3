students = []

for i in range(10):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Roll Number: "))
    name = input("Name: ")

    marks = []
    for j in range(5):
        mark = float(input(f"Marks of Subject {j + 1}: "))
        marks.append(mark)

    marks_tuple = tuple(marks)

    total = sum(marks_tuple)
    percentage = total / 5

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": marks_tuple,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)


print("\n========== STUDENT RESULTS ==========")

for s in students:
    print("\nRoll No:", s["roll_no"])
    print("Name:", s["name"])
    print("Marks:", s["marks"])
    print("Total:", s["total"])
    print("Percentage:", s["percentage"])
    print("Grade:", s["grade"])


average = sum(s["percentage"] for s in students) / len(students)

print("\nClass Average Percentage:", average)


highest = max(s["percentage"] for s in students)
lowest = min(s["percentage"] for s in students)

print("\nHighest Scorer(s):")
for s in students:
    if s["percentage"] == highest:
        print(s["name"], s["percentage"])


print("\nLowest Scorer(s):")
for s in students:
    if s["percentage"] == lowest:
        print(s["name"], s["percentage"])


print("\nStudents Above Class Average:")
for s in students:
    if s["percentage"] > average:
        print(s["name"])


print("\nStudents Failed in One or More Subjects:")
for s in students:
    if any(mark < 40 for mark in s["marks"]):
        print(s["name"])


grade_students = {
    "A": [],
    "B": [],
    "C": [],
    "D": [],
    "F": []
}

for s in students:
    grade_students[s["grade"]].append(s["name"])


print("\nStudents According to Grade:")
for grade, names in grade_students.items():
    print(grade, ":", names)


names = [s["name"] for s in students]
sorted_names = sorted(names)

print("\nNames in Alphabetical Order:")
for name in sorted_names:
    print(name)


highest1 = -1
highest2 = -1
second_student = None

for s in students:
    percentage = s["percentage"]

    if percentage > highest1:
        highest2 = highest1
        highest1 = percentage
    elif highest1 > percentage > highest2:
        highest2 = percentage

for s in students:
    if s["percentage"] == highest2:
        second_student = s
        break

print("\nSecond Highest Scorer:")
if second_student:
    print(second_student["name"], second_student["percentage"])
else:
    print("No second highest scorer")


subject_averages = []

for j in range(5):
    total_subject = sum(s["marks"][j] for s in students)
    avg_subject = total_subject / len(students)
    subject_averages.append(avg_subject)

highest_subject_average = max(subject_averages)
subject_number = subject_averages.index(highest_subject_average) + 1

print("\nSubject with Highest Class Average:")
print("Subject", subject_number)
print("Average Marks:", highest_subject_average)


name_count = {}

for name in names:
    name_count[name] = name_count.get(name, 0) + 1

print("\nDuplicate Student Names:")
duplicates = []

for name, count in name_count.items():
    if count > 1:
        duplicates.append(name)
        print(name, "appeared", count, "times")

if len(duplicates) == 0:
    print("No duplicate names found")