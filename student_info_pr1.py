roll_no = int(input("Enter Roll No: "))
name = input("Enter Name: ")
age = int(input("Enter Age: "))

marks1 = float(input("Enter Subject 1 Marks: "))
marks2 = float(input("Enter Subject 2 Marks: "))
marks3 = float(input("Enter Subject 3 Marks: "))

total = marks1 + marks2 + marks3
percentage = total / 3

if (marks1 >= 40) and (marks2 >= 40) and (marks3 >= 40):
    result = "PASS"
else:
    result = "FAIL"

print("\nStudent Information")
print("----------------------------")
print("Roll No   :", roll_no)
print("Name      :", name)
print("Age       :", age)
print("Total     :", total)
print("Percentage:", round(percentage, 2), "%")
print("Result    :", result)