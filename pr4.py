import numpy as np

batch = input("Enter Batch Name: ").strip()

department = batch.split("-", 2)[2].replace("_", " ")

subjects = (
    "Python",
    "Data Science",
    "Database",
    "Statistics",
    "Machine Learning"
)

students = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ").strip()
    students.append(name)

print("\nStudent Roll Numbers")
for roll, name in zip(range(1, 11), students):
    print(roll, "-", name)

marks = []

print("\nEnter marks out of 100")

for i in range(10):
    print(f"\nEnter marks for {students[i]}")
    student_marks = []

    for subject in subjects:
        mark = float(input(f"{subject}: "))
        student_marks.append(mark)

    marks.append(student_marks)

marks = np.array(marks)

total_marks = np.sum(marks, axis=1)
percentage = total_marks / 5

subject_average = np.mean(marks, axis=0)

highest_mark = np.max(marks)
lowest_mark = np.min(marks)

highest_student_index = np.argmax(total_marks)
lowest_student_index = np.argmin(total_marks)

class_average = np.mean(percentage)

highest_average_subject_index = np.argmax(subject_average)
lowest_average_subject_index = np.argmin(subject_average)

print("\n" + "=" * 60)
print("STUDENT PERFORMANCE")
print("=" * 60)

for i in range(10):
    print(
        f"{i + 1}. {students[i]:20} "
        f"Total = {total_marks[i]:6.2f} "
        f"Percentage = {percentage[i]:6.2f}%"
    )

print("\nSubject Average Marks")

for i in range(5):
    print(f"{subjects[i]:20} : {subject_average[i]:.2f}")

print("\nHighest Mark in Class :", highest_mark)
print("Lowest Mark in Class  :", lowest_mark)

print(
    "\nHighest Scoring Student:",
    students[highest_student_index],
    f"({total_marks[highest_student_index]:.2f})"
)

print(
    "Lowest Scoring Student :",
    students[lowest_student_index],
    f"({total_marks[lowest_student_index]:.2f})"
)

print("Overall Class Average  :", f"{class_average:.2f}%")

print(
    "Highest Average Subject:",
    subjects[highest_average_subject_index]
)

print(
    "Lowest Average Subject :",
    subjects[lowest_average_subject_index]
)

print("\nMarks of First 3 Students in Last 2 Subjects:")
print(marks[:3, -2:])

search_subject = input("\nEnter subject to search: ").strip()

if search_subject in subjects:
    print(
        search_subject,
        "exists at index",
        subjects.index(search_subject)
    )
else:
    print(search_subject, "does not exist in subject tuple")

distinction_students = []

for i in range(10):
    if percentage[i] >= 85:
        distinction_students.append(students[i])

failed_students = []

for i in range(10):
    if np.any(marks[i] < 40):
        failed_students.append(students[i])

above_average_students = []

for i in range(10):
    if percentage[i] > class_average:
        above_average_students.append(students[i])

reversed_students = students[::-1]

alphabetical_students = sorted(students)

print("\nDistinction Students")
print(distinction_students)

print("\nFailed Students")
print(failed_students)

print("\nStudents Above Class Average")
print(above_average_students)

print("\nReversed Student List")
print(reversed_students)

print("\nAlphabetical Order")
print(alphabetical_students)

print("\n" + "=" * 60)
print("ACADEMIC SUMMARY REPORT")
print("=" * 60)

print("Batch Name                  :", batch)
print("Department Name             :", department)
print("Total Number of Students   :", len(students))
print("Overall Class Average      :", f"{class_average:.2f}%")
print("Highest Scoring Student    :", students[highest_student_index])
print("Lowest Scoring Student     :", students[lowest_student_index])
print("Subject with Highest Avg   :", subjects[highest_average_subject_index])
print("Subject with Lowest Avg    :", subjects[lowest_average_subject_index])
print("Number of Distinction      :", len(distinction_students))
print("Number of Failed Students  :", len(failed_students))

print("=" * 60)