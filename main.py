
students = []


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_name():
    while True:
        name = input("Enter student name: ").strip()

        if name == "":
            print("Name cannot be empty. Please try again.")
        else:
            return name


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


def add_student():
    name = get_name()

    maths = get_marks("Maths")
    physics = get_marks("Physics")
    python = get_marks("Python")

    total = maths + physics + python
    average = total / 3
    grade = calculate_grade(average)

    student = [name, maths, physics, python, total, average, grade]
    students.append(student)

    print("Student added successfully!")


def show_students():
    if len(students) == 0:
        print("No students added yet.")
    else:
        for student in students:
            print("\nName:", student[0])
            print("Maths:", student[1])
            print("Physics:", student[2])
            print("Python:", student[3])
            print("Total:", student[4])
            print("Average:", round(student[5], 2))
            print("Grade:", student[6])


def show_topper():
    if len(students) == 0:
        print("No students added yet.")
        return

    topper = students[0]

    for student in students:
        if student[5] > topper[5]:
            topper = student

    print("\nTop Performer:", topper[0])
    print("Average:", round(topper[5], 2))
    print("Grade:", topper[6])


def main():
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYZER =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Show Top Performer")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            show_students()

        elif choice == "3":
            show_topper()

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice.")


main()
