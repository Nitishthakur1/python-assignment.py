# -------------------------------
# 1. Grade Checker
# -------------------------------
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")


# -------------------------------
# 2. Student Grades (Dictionary)
# -------------------------------
students = {}

while True:
    print("\n1. Add Student")
    print("2. Update Student Grade")
    print("3. View All Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        students[name] = grade
        print("Student added!")

    elif choice == "2":
        name = input("Enter student name: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print("Updated!")
        else:
            print("Student not found!")

    elif choice == "3":
        print("\nAll Students:")
        for name, grade in students.items():
            print(name, ":", grade)

    elif choice == "4":
        break

    else:
        print("Invalid choice!")


# -------------------------------
# 3. Write to File
# -------------------------------
with open("sample.txt", "w") as file:
    file.write("Hello, this is my file.\n")
    file.write("Learning Python file handling.\n")

print("File written successfully!")


# -------------------------------
# 4. Read from File
# -------------------------------
with open("sample.txt", "r") as file:
    content = file.read()
    print("\nFile Content:\n", content)
    