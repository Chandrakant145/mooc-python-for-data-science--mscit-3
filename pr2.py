names = []

marks = []

for i in range(10):
    name = input("Enter Student Name: ")
    mark = float(input("Enter Marks: "))
    names.append(name)
    marks.append(mark)

marks_tuple = tuple(marks)

student = {}

for i in range(10):
    student[names[i]] = marks[i]

highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

print("\nStudent Dictionary")
print(student)

print("\nMarks Tuple")
print(marks_tuple)

print("\nHighest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", round(average, 2))

print("\nStudents Scoring Above Average")
for i in range(10):
    if marks[i] > average:
        print(names[i], "-", marks[i])

unique_marks = set(marks)

print("\nUnique Marks")
print(unique_marks)