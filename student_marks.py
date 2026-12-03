students=[]
def add_student():
    name = input("Enter student name: ")
    m1=float(input("enter subject 1 marks:"))
    m2=float(input("enter subject 2 marks:"))
    m3=float(input("enter subject 3 marks:"))
    total=m1+m2+m3
    average=total/3
    if m1 >= 35 and m2 >= 35 and m3 >= 35:
        result = "Pass"
    else:
        result = "Fail"
    student = {"name": name , "total": total, "average": average, "result": result}
    students.append(student)
    print("\nStudent added successfully!")
    print("total:", total)
    print("average:", average)
    print("result:", result) 
add_student()
print("\nStudent records:")
print(students)