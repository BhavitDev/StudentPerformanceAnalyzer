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


def add_student():
    name = input("Enter student name: ")

    Calculus = float(input("Enter Calculus marks: "))
    Electrical = float(input("Enter Electrical marks: "))
    Digital_Desgin = float(input("Enter Digital_Desgin marks: "))

    total = Calculus + Electrical + Digital_Desgin
    average = total / 3
    grade = calculate_grade(average)

    student = [name, Calculus, Electrical, Digital_Desgin, total, average, grade]
    students.append(student)

    print("Student added successfully!")


def show_students():
    if len(students) == 0:
        print("No students added yet.")
    else:
        for student in students:
            print("\nName:", student[0])
            print("Calculus:", student[1])
            print("Electrical:", student[2])
            print("Digital_Desgin:", student[3])
            print("Total:", student[4])
            print("Average:", student[5])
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
    print("Average:", topper[5])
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