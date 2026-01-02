from student import add_student, view_students, delete_student
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Name: ")
        email = input("Email: ")
        if not email.endswith("@gmail.com"):
            print("Invalid email. Only @gmail.com is allowed.")
        course = input("Course: ")
        add_student(name, email, course)
        continue
    elif choice == 2:
        view_students()
    elif choice == 3:
        sid = int(input("Enter Student ID: "))
        delete_student(sid)
    elif choice == 4:
        print("Thank you!")
        break
    else:
        print("Invalid Choice")
