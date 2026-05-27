def add_grade(student_grades):
    print("Entering grade.")
    name, grade = input(grade_prompt).split()
    student_grades[name] = grade


def delete_name(student_grades):
    print("Deleting grade.")
    name = input(delete_prompt)
    del student_grades[name]


def print_grades(student_grades):
    print("Printing grades.")
    for name, grade in student_grades.items():
        print(name, "has a", grade)


student_grades = {}  # Create an empty dict
grade_prompt = 'Enter name and grade (Ex. "Bob A+"): '
delete_prompt = "Enter name to delete: "
menu_prompt = ("1. Add/modify student grade\n"
               "2. Delete student grade\n"
               "3. Print student grades\n"
               "4. Quit\n\n"
               "Enter menu choice: ")

command = input(menu_prompt).lower().strip()

while command != "4":  # Exit when user enters "4"
    if command == "1":
        add_grade(student_grades)
    elif command == "2":
        delete_name(student_grades)
    elif command == "3":
        print_grades(student_grades)
    else:
        print("Unrecognized command.")

    command = input("\nEnter menu choice: ").lower().strip()