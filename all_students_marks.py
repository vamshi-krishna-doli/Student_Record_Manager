
import json

# Load saved records
try:
    with open("students.json", "r") as file:
        students = json.load(file)
except FileNotFoundError:
    students = []
except json.JSONDecodeError:
    students = []


# Validate marks
def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# Save records
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student():
    name = input("Enter student name: ")

    m1 = get_marks("Subject 1")
    m2 = get_marks("Subject 2")
    m3 = get_marks("Subject 3")

    total = m1 + m2 + m3
    average = total / 3

    if m1 >= 35 and m2 >= 35 and m3 >= 35:
        result = "Pass"
    else:
        result = "Fail"

    student = {
        "name": name,
        "total": total,
        "average": round(average, 2),
        "result": result
    }

    students.append(student)
    save_students()

    print("\nStudent added successfully!")
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Result:", result)


# View all students
def view_students():
    if not students:
        print("No student records found.")
        return

    print("\nALL STUDENT RECORDS")

    for student in students:
        print(student)


# Search student
def search_student():
    name = input("Enter student name to search: ")

    found = False

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent found:")
            print(student)
            found = True

    if not found:
        print("Student not found.")


# Main menu
while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Thank you for using Student Record Manager!")
        break

    else:
        print("Invalid choice! Select 1, 2, 3 or 4.")
