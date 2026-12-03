students=[]
def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))
    student = {"name": name, "marks": marks}
    students.append(student)
    print("Student added successfully!")
add_student()
print("\nStudent records:")
print(students)