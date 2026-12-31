# Simple Student Attendance Checker


def get_student_name():
    """Ask for the student's name."""
    student_name = input("Enter student name: ").strip()
    if student_name == "":
        student_name = "Student"
        print("No name entered. Using 'Student' as default.")
    return student_name


def calculate_attendance(total_classes, attended_classes):
    """Calculate and return the attendance percentage."""
    attendance_percentage = (attended_classes / total_classes) * 100
    return attendance_percentage


def display_result(student_name, course_name, attendance_percentage):
    """Display the attendance percentage and exam eligibility."""
    print("\n----------------------------------------")
    print(f"Student Name: {student_name}")
    print(f"Attendance Percentage: {attendance_percentage:.2f}%")

    if attendance_percentage >= 75:
        print("Status: Allowed for exam")
    else:
        print("Status: Not allowed for exam")
    print("----------------------------------------")


def main():
    """Run the attendance checker program."""
    print("========================================")
    print("       Student Attendance Checker       ")
    print("========================================")

    try:
        student_name = get_student_name()
        course_name = input("Enter student course: ").strip()
        total_classes = int(input("Enter total classes held: "))
        attended_classes = int(input("Enter classes attended: "))

        # Basic logical checks
        if total_classes <= 0:
            print("Error: Total classes held must be greater than 0.")
        elif attended_classes < 0:
            print("Error: Attended classes cannot be negative.")
        elif attended_classes > total_classes:
            print("Error: Attended classes cannot be more than total classes held.")
        else:
            attendance_percentage = calculate_attendance(total_classes, attended_classes)
            display_result(student_name, attendance_percentage)

    except ValueError:
        print("Error: Please enter valid whole numbers for classes.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram cancelled. Goodbye!")


main()
