# Add Student
def add_student():

    print("\n ADD STUDENT ")

    student_id = input("Enter Student ID: ")

    name = input("Enter Student Name: ")

    age = int(input("Enter Age: "))

    course = input("Enter Course: ")

    marks = float(input("Enter Marks: "))

    grade = calculate_grade(marks)

    # Create a dictionary
    student = {
        "ID": student_id,
        "Name": name,
        "Age": age,
        "Course": course,
        "Marks": marks,
        "Grade": grade
    }

    # Add dictionary into list
    students.append(student)

    print("Student Added Successfully!\n")


# View All Students
def view_students():

    print("\n ALL STUDENTS ")

    # Check if list is empty
    if len(students) == 0:
        print("No student records found.\n")
        return

    # Print every student
    for student in students:

        print("-------------------------")
        print("ID     :", student["ID"])
        print("Name   :", student["Name"])
        print("Age    :", student["Age"])
        print("Course :", student["Course"])
        print("Marks  :", student["Marks"])
        print("Grade  :", student["Grade"])

    print()

# Search Student
def search_student():

    print("\n SEARCH STUDENT ")

    search_id = input("Enter Student ID: ")

    found = False

    for student in students:

        if student["ID"] == search_id:

            print("\nStudent Found")
            print("ID:", student["ID"])
            print("Name:", student["Name"])
            print("Age:", student["Age"])
            print("Course:", student["Course"])
            print("Marks:", student["Marks"])
            print("Grade:", student["Grade"])

            found = True
            break

    if found == False:
        print("Student not found.\n")

# Update Student
def update_student():

    print("\n UPDATE STUDENT")

    search_id = input("Enter Student ID: ")

    found = False

    for student in students:

        if student["ID"] == search_id:

            print("Student Found!")

            student["Name"] = input("Enter New Name: ")

            student["Age"] = int(input("Enter New Age: "))

            student["Course"] = input("Enter New Course: ")

            student["Marks"] = float(input("Enter New Marks: "))

            student["Grade"] = calculate_grade(student["Marks"])

            print("Student Updated Successfully!")

            found = True
            break

    if found == False:
        print("Student not found.")

# Delete Student
def delete_student():

    print("\n DELETE STUDENT")

    search_id = input("Enter Student ID: ")

    found = False

    for student in students:

        if student["ID"] == search_id:

            students.remove(student)

            print("Student Deleted Successfully!")

            found = True
            breakat 

    if found == False:
        print("Student not found.")

# store all students in a list
students = []

def calculate_grade(marks):

    if marks >= 90:
        return "A+"

    elif marks >= 80:
        return "A"

    elif marks >= 70:
        return "B"

    elif marks >= 60:
        return "C"

    elif marks >= 50:
        return "D"

    else:
        return "F"


# Main Program
while True:
    print(" STUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")