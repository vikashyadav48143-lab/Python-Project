#Week2#
import csv
import json

students_file = "students.csv"
contacts = {}


def contact_book():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View Contacts")
        print("6. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            contacts[name] = phone
            print("Contact Added!")

        elif choice == "2":
            name = input("Search Name: ")
            print("Phone:", contacts.get(name, "Not Found"))

        elif choice == "3":
            name = input("Update Name: ")
            if name in contacts:
                contacts[name] = input("New Phone: ")
                print("Updated!")
            else:
                print("Contact Not Found")

        elif choice == "4":
            name = input("Delete Name: ")
            contacts.pop(name, None)
            print("Deleted!")

        elif choice == "5":
            print(contacts)

        elif choice == "6":
            break


def word_counter():
    text = input("Enter Text: ")

    freq = {}

    for word in text.lower().split():
        freq[word] = freq.get(word, 0) + 1

    print("\nWord Frequency:")
    for word, count in freq.items():
        print(word, ":", count)


def pattern():
    rows = int(input("Enter Rows: "))

    for i in range(1, rows + 1):
        for j in range(i):
            print("*", end=" ")
        print()


def largest_smallest():
    numbers = list(map(int, input("Enter Numbers: ").split()))

    print("Largest =", max(numbers))
    print("Smallest =", min(numbers))


def sort_students():
    students = [
        ("Raj", 85),
        ("Amit", 92),
        ("Neha", 78),
        ("Karan", 88)
    ]

    students.sort(key=lambda x: x[1])

    print("\nSorted by Marks:")
    for student in students:
        print(student)


def json_reader():
    filename = input("Enter JSON File Name: ")

    try:
        with open(filename, "r") as file:
            data = json.load(file)

        print(json.dumps(data, indent=4))

    except FileNotFoundError:
        print("File Not Found")


def add_student():
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = input("Marks: ")

    with open(students_file, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, marks])

    print("Student Added!")


def view_students():
    try:
        with open(students_file, "r") as file:
            reader = csv.reader(file)

            print("\nROLL\tNAME\tMARKS")
            for row in reader:
                print("\t".join(row))

    except FileNotFoundError:
        print("No Student Records Found")


def student_management():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            break


while True:

    print("\n========== MAIN MENU ==========")
    print("1. Contact Book")
    print("2. Word Counter")
    print("3. Pattern Printing")
    print("4. Largest & Smallest")
    print("5. Sort Using Lambda")
    print("6. JSON Reader")
    print("7. Student Management")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        contact_book()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        pattern()

    elif choice == "4":
        largest_smallest()

    elif choice == "5":
        sort_students()

    elif choice == "6":
        json_reader()

    elif choice == "7":
        student_management()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
