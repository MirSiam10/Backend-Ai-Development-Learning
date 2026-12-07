
students = {
    "Rahim": 78,
    "Salma": 92,
    "Karim": 35,
    "Nila": 64
}


# 1. Print every student's name and marks
print("Student Marks:")

for name, marks in students.items():
    print(f"\n{name} -> {marks}")


# # 2. Give each student a grade
# print("\nStudent Grades:")

# for name, marks in students.items():

    if int(marks) >= 80:
        print("grade = A+")
    elif marks >= 60:
       print("grade = A+")
    elif marks >= 40:
       print("grade = A+")
    else:
        print("grade = F")

    # print(f"{name} -> {grade}")


# 3. Calculate total and average marks
total = sum(students.values())
average = total / len(students)

print("\nClass Result:")
print("Total Marks:", total)
print("Average Marks:", average)


# 4. Find the student with the highest marks
highest_student = max(students, key=students.get)

print("\nHighest Scorer:", highest_student)


# 7. Make a list of students who passed
passed_students = []

for name, marks in students.items():
    if marks >= 40:
        passed_students.append(name)

print("\nPassed Students:", passed_students)


# 8. Create a function to return grades
def get_grade(marks):

    if marks >= 80:
        return "A+"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"


print("\nGrades Using Function:")

for name, marks in students.items():
    print(f"{name} -> {get_grade(marks)}")
