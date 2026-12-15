# Student Management System - By Raja M
# Backend Project - Python

students = []

def add_student():
    name = input("Student Peru: ")
    roll = input("Roll No: ")
    students.append({"name": name, "roll": roll})
    print("Student Add Ayadu!")

def show_students():
    print("\n--- Students List ---")
    for s in students:
        print(f"Name: {s['name']}, Roll: {s['roll']}")
    print("---------------------")

while True:
    print("\n1. Add Student")
    print("2. Show Students")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Wrong Choice!")