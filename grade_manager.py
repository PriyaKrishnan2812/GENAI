# Store student records as a list of dictionaries
students = []


# Function to calculate grade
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


# Function to add a student

def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Error: Student name cannot be empty!")
        return

    while True:
        try:
            mark_input = input("Enter student mark (0-100): ").strip()

            if not mark_input:
                print("Error: Mark cannot be empty!")
                continue

            mark = float(mark_input)

            # Check for invalid numeric values
            if not 0 <= mark <= 100:
                print("Error: Marks must be between 0 and 100!")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a valid number.")

        except OverflowError:
            print("Error: Number is too large!")

    students.append({
        "name": name,
        "mark": mark,
        "grade": get_grade(mark)
    })

    print("Student added successfully!")


# Function to display results
def show_results():
    if not students:
        print("\nNo student records available!")
        return

    print("\n" + "=" * 42)
    print("             STUDENT RESULTS")
    print("=" * 42)

    # Display table headings
    print(f"{'Name':<20} {'Mark':>10} {'Grade':>8}")
    print("-" * 42)

    # Display student records
    for student in students:
        print(
            f"{student['name']:<20} "
            f"{student['mark']:>10.1f} "
            f"{student['grade']:>8}"
        )

    print("-" * 42)

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average: {average:.1f}")
    print(f"Highest: {highest:g}")
    print(f"Lowest:  {lowest:g}")
    print("=" * 42)


# Main menu loop
def main():
    while True:
        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you for using Student Grade Manager!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


# Run the program
if __name__ == "__main__":
    main()
