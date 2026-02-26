students1 = {}

def load_data():
    try:
        with open("students1.txt", "r") as file:
            for line in file:
                try:
                    roll, name, marks = line.strip().split(",")
                    students1[roll] = {
                        "Name": name,
                        "Marks": int(marks)
                    }
                except:
                    print("Skipping invalid record in file.")
    except FileNotFoundError:
        print("No existing file found. Starting fresh.\n")


# Save data
def save_data():
    with open("students1.txt", "w") as file:
        for roll, details in students1.items():
            file.write(f"{roll},{details['Name']},{details['Marks']}\n")


# Add student
def add_student():
    try:
        roll = input("Enter Roll Number: ").strip()

        if roll == "":
            print("Roll number cannot be empty!\n")
            return

        if " " in roll:
            print("Roll number should not contain spaces!\n")
            return

        if roll in students1:
            print("Roll number already exists!\n")
            return

        name = input("Enter Name: ").strip()

        if name == "":
            print("Name cannot be empty!\n")
            return

        marks = int(input("Enter Marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!\n")
            return

        students1[roll] = {
            "Name": name,
            "Marks": marks
        }

        save_data()
        print("Student Added Successfully!\n")

    except ValueError:
        print("Invalid input! Marks must be a number.\n")


# Display students
def display_student():
    if not students1:
        print("No Student Records Found.\n")
    else:
        print("\nStudent Records:")
        for roll, details in students1.items():
            print(f"Roll No: {roll}")
            print(f"Name   : {details['Name']}")
            print(f"Marks  : {details['Marks']}")
            print("----------------------")

def search_student():
    roll = input("Enter Roll Number to Search: ").strip()
    if roll in students1:
        print("Student Found:")
        print("Name :", students1[roll]["Name"])
        print("Marks:", students1[roll]["Marks"])
    else:
        print("Student Not Found.")
    print()

# Delete student
def delete_student():
    roll = input("Enter Roll Number to Delete: ").strip()
    if roll in students1:
        del students1[roll]
        save_data()
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found.")
    print()

load_data()

while True:
    print("===== Student Record System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            display_student()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            print("Exiting Program...")
            break
        else:
            print("Please choose between 1 and 5.\n")

    except ValueError:
        print("Invalid input! Enter a number.\n")