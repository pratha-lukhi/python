print("welcome to student management system")


students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 2, "name": "Bob", "marks": 78},
    {"id": 3, "name": "Rahul", "marks": 92},
    {"id": 4, "name": "Priya", "marks": 80}
]



print("1. Add a new student")
print("2. display all students name and marks")
print("3. remove a student")
print("4. updated student marks")
print("5. search student by ID")
print("6. sort student by marks")
print("7. display student scroing more than 80")
print("8. end programme")


choice = int(input("enter your choice from the above options: "))


if choice == 1:
    student_id=int(input("enter student ID : "))
    name=input("enter student name : ")
    marks=int(input("enter student marks : "))

    new_student ={
        "id":student_id,
        "name":name,
        "marks":marks
    }


    students.append(new_student)
    print("student added successfully")
    print(students)



elif choice==2:
    for student in students:
        print("name :",student["name"])
        print("marks :",student["marks"])    


elif choice==3:
    student_id=int(input("enter student ID to remove : "))


    found=False



    for student in students:
        if student["id"]== student_id:
            students.remove(student)
            found=True
            print("student remove successfully!")
            break

    if found==False:
        print("student not found")

    print("updated list :",students)




elif choice==4:
    student_id=int(input("enter student ID : "))
    found=False

    for student in students:
        if student["id"]==student_id:
            student["marks"]==int(input("enter new marks: "))
            found=True
            print("marks updated successfully!")
            break

    if found==False:
        print("student not found")

    print("updated list:",students)


elif choice==5:
    student_id=int(input("enter student ID to search: "))
    found=False


    for student in students:
        if student["id"]==student_id:
            print("ID",student["id"])
            print("name",student["name"])
            print("marks",student["marks"])
            found=True
            break
        if found ==False:
            print("student not found")

elif choice==6:
    students.sort(key=lambda student:student["marks"],reverse = True)

    print("Students sorted by marks :")
    for student in students:
        print(student)



elif choice==7:
    print("students scroing more than 80 marks.")
    found=False


    for student in students:
        if student ["marks"]>80:
            print(student)
            found=True


    if found==False:
        print("no student scored more than 80 marks.")


elif choice==8:
        print("thak you for using this program")

else:
    print("Invalid choice! Please enter a number from 1 to 8.")                        