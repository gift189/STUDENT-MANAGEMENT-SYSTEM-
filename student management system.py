# student_management_system.py

students = {}

def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student ID already exists!")
        return
    
    name = input("Enter Full Name: ")
    program = input("Enter Program/Class: ")
    subjects = {}
    for i in range(3):
        subject = input(f"Enter Subject {i+1} Name: ")
        while True:
            try:
                mark = float(input(f"Enter {subject} Mark (0-100): "))
                if 0 <= mark <= 100:
                    subjects[subject] = mark
                    break
                else:
                    print("Mark must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    students[student_id] = {
        "name": name,
        "program": program,
        "subjects": subjects
    }
    print("Student added successfully!")

