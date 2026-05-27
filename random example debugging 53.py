student_grades = {
    "Andrew": [56, 79, 90, 22, 50],
    "Nisreen": [88, 62, 68, 75, 78],
    "Alan": [95, 88, 92, 85, 85],
    "Chang": [76, 88, 85, 82, 90],
    "Tricia": [99, 92, 95, 89, 99],
}

# Pt 1
highest_grade = 0
for student in student_grades.keys():
    grade_sum = sum(student_grades[student])
    if grade_sum > highest_grade:
        highest_grade = grade_sum
        highest_grade_name = student
    grade_sum = 0
print("Student with highest percent grade")
print(f"{highest_grade_name}: {str(highest_grade / 5)}")
print()

# Pt 2
assgn1 = 0
assgn2 = 0
assgn3 = 0
assgn4 = 0
assgn5 = 0
for grades in student_grades.values():
    assgn1 += grades[0]
    assgn2 += grades[1]
    assgn3 += grades[2]
    assgn4 += grades[3]
    assgn5 += grades[4]
print(f"Assignment 1 average: {assgn1 / len(student_grades)}")
print(f"Assignment 2 average: {assgn2 / len(student_grades)}")
print(f"Assignment 3 average: {assgn3 / len(student_grades)}")
print(f"Assignment 4 average: {assgn4 / len(student_grades)}")
print(f"Assignment 5 average: {assgn5 / len(student_grades)}")
print()

# Pt 3
print("Final percent grades with curve")
for student in student_grades.keys():
    grade_sum = sum(student_grades[student])
    grade_sum_perc = (grade_sum / highest_grade) * 100
    print(f"{student}: {grade_sum_perc}")