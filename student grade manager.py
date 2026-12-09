
students = []

# Calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Add student
def add_student():
    name = input("Enter student name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    while True:
        try:
            mark = int(input("Enter mark (0-100): "))

            if mark < 0 or mark > 100:
                print("Mark must be between 0 and 100.")
            else:
                break

        except ValueError:
            print("Invalid input! Enter a number.")

    students.append({"name": name, "mark": mark})
    print("Student added successfully!")


# Show results
def show_results():
    if len(students) == 0:
        print("No student records found!")
        return

    print("\nName         Mark    Grade")

    total = 0
    marks = []

    for student in students:
        name = student["name"]
        mark = student["mark"]
        grade = get_grade(mark)

        print(f"{name:<13}{mark:<8}{grade}")

        total += mark
        marks.append(mark)

    average = total / len(students)

    print(f"\nAverage: {average:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")


# Main menu
while True:
    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
