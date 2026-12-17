# Dara Wright
# CIS261
# WK10 VIBE Coding
#
# Student Grade Calculator
#
# VIBE usage documentation:
# I used AI-assisted (VIBE) coding to help build this program. The prompt I
# worked from was: "I need help creating a Python program called Student
# Grade Calculator" with data requirements (student name, student ID, three
# test scores, calculated average, and letter grade A=90-100, B=80-89,
# C=70-79, D=60-69, F=below 60), program features (add students, calculate
# average and grade automatically, display all students in a formatted
# table, class statistics, case-insensitive search by name, save to
# student_grades.txt, load on startup, ESC to exit), a list of dictionaries
# with keys 'name', 'id', 'test1', 'test2', 'test3', 'average', 'grade',
# pipe-delimited file format name|id|test1|test2|test3|average|grade, and
# additional requirements (functions, file error handling, clear messages,
# scores to 2 decimal places, multiple students).
#
# What the AI generated: the overall menu-driven structure, the separate
# functions for adding, displaying, searching, statistics, saving, and
# loading, and the input-validation loops.
#
# What I reviewed and changed: I checked that the letter-grade cutoffs match
# the lab guide (A 90-100, B 80-89, C 70-79, D 60-69, F below 60), that
# averages show two decimal places, that the save file uses the required
# pipe-delimited format, and that invalid names, IDs, and scores are
# rejected with clear messages instead of crashing the program.
#
# How I tested it: I added the guide's test students (Alice Johnson S1001
# 95/88/92, Bob Smith S1002 78/82/75, Jamie Smith S1003 65/98/75), displayed
# the table, searched for an existing name and a name that does not exist,
# checked the class statistics, saved and exited, then restarted the program
# to confirm the students loaded back from student_grades.txt.

# Name of the data file required by the lab guide.
DATA_FILE = "student_grades.txt"


def calculate_average(scores):
    """Return the average of a student's three test scores."""
    return sum(scores) / len(scores)


def letter_grade(average):
    """Return the letter grade for an average, using the guide's cutoffs."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(filename=DATA_FILE):
    """Load students from the pipe-delimited data file if it exists.

    Each line is stored as:
    name|id|test1|test2|test3|average|grade
    A missing file simply means there are no saved students yet, and any
    damaged line is skipped so one bad record cannot crash the program.
    """
    students = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) != 7:
                    continue
                try:
                    scores = [float(parts[2]), float(parts[3]), float(parts[4])]
                except ValueError:
                    continue
                # Recalculate the average and grade so the loaded data is
                # always consistent with the stored test scores.
                average = calculate_average(scores)
                students.append({
                    "name": parts[0],
                    "id": parts[1],
                    "test1": scores[0],
                    "test2": scores[1],
                    "test3": scores[2],
                    "average": average,
                    "grade": letter_grade(average),
                })
    except FileNotFoundError:
        # First run: no saved data yet, so start with an empty list.
        pass
    return students


def save_students(students, filename=DATA_FILE):
    """Save all students to the data file in pipe-delimited format."""
    try:
        with open(filename, "w") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Saved {len(students)} student(s) to {filename}.")
    except OSError as error:
        print(f"Could not save to {filename}: {error}")


def get_valid_name():
    """Ask for a student name until a valid one is entered."""
    while True:
        name = input("Student name: ").strip()
        if name and all(character.isalpha() or character.isspace()
                        for character in name):
            return name
        print("Please enter a valid name using letters and spaces only.")


def get_valid_student_id(students):
    """Ask for a student ID until a valid, unused one is entered."""
    while True:
        student_id = input("Student ID: ").strip().upper()
        if not student_id or not student_id.isalnum():
            print("Please enter a valid student ID (letters and numbers).")
            continue
        if any(student["id"] == student_id for student in students):
            print("That student ID is already in use. Please enter another.")
            continue
        return student_id


def get_valid_score(number):
    """Ask for one test score until a number from 0 to 100 is entered."""
    while True:
        try:
            score = float(input(f"Test {number} score (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(students):
    """Add one student, with validated name, ID, and three test scores."""
    name = get_valid_name()
    student_id = get_valid_student_id(students)
    scores = [get_valid_score(number) for number in range(1, 4)]
    average = calculate_average(scores)
    students.append({
        "name": name,
        "id": student_id,
        "test1": scores[0],
        "test2": scores[1],
        "test3": scores[2],
        "average": average,
        "grade": letter_grade(average),
    })
    print(f"Added {name} ({student_id}) - Average: {average:.2f}, "
          f"Grade: {letter_grade(average)}")


def display_student_row(student):
    """Print one student as a formatted table row."""
    print(f"{student['name']:<20}{student['id']:<12}"
          f"{student['test1']:<10.2f}{student['test2']:<10.2f}"
          f"{student['test3']:<10.2f}"
          f"{student['average']:<10.2f}{student['grade']}")


def display_all_students(students):
    """Display every student in a formatted table."""
    if not students:
        print("No students yet. Add a student first.")
        return
    print(f"\n{'Name':<20}{'Student ID':<12}{'Test 1':<10}{'Test 2':<10}"
          f"{'Test 3':<10}{'Average':<10}Grade")
    print("-" * 78)
    for student in students:
        display_student_row(student)


def search_student(students):
    """Search for a student by name, ignoring upper/lower case."""
    if not students:
        print("No students yet. Add a student first.")
        return
    search_name = input("Enter the student name to search for: ").strip().lower()
    matches = [student for student in students
               if search_name in student["name"].lower()]
    if not matches:
        print("Student not found.")
        return
    print(f"\n{'Name':<20}{'Student ID':<12}{'Test 1':<10}{'Test 2':<10}"
          f"{'Test 3':<10}{'Average':<10}Grade")
    print("-" * 78)
    for student in matches:
        display_student_row(student)


def class_statistics(students):
    """Show the class average and the highest and lowest averages."""
    if not students:
        print("No students yet. Add a student first.")
        return
    averages = [student["average"] for student in students]
    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    print(f"\nNumber of students: {len(students)}")
    print(f"Class average: {sum(averages) / len(averages):.2f}")
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average: {lowest['average']:.2f} ({lowest['name']})")


def main():
    """Run the menu until the user saves and exits, or presses ESC."""
    students = load_students()
    if students:
        print(f"Loaded {len(students)} student(s) from {DATA_FILE}.")
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by name")
        print("4. Class statistics")
        print("5. Save and exit (or press ESC then Enter)")
        choice = input("Choose an option: ").strip()
        if choice == "\x1b" or choice == "5":
            save_students(students)
            print("Goodbye!")
            break
        elif choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            class_statistics(students)
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
