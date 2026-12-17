"""Student Grade Calculator - CIS261 Week 10 Vibe Coding Lab"""

def letter_grade(avg):
    if avg >= 90: return 'A'
    if avg >= 80: return 'B'
    if avg >= 70: return 'C'
    if avg >= 60: return 'D'
    return 'F'

def load_students(filename='students.txt'):
    students = []
    try:
        with open(filename) as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    name = parts[0]
                    scores = [float(x) for x in parts[1:]]
                    students.append((name, scores))
    except FileNotFoundError:
        pass
    return students

def save_students(students, filename='students.txt'):
    with open(filename, 'w') as f:
        for name, scores in students:
            f.write(f"{name},{scores[0]},{scores[1]},{scores[2]}\n")

def add_student(students):
    while True:
        name = input("Student name: ").strip()
        if name and all(c.isalpha() or c.isspace() for c in name):
            break
        print("Please enter a valid name (letters only).")
    scores = []
    for i in range(1, 4):
        while True:
            try:
                score = float(input(f"Score {i} (0-100): "))
                if 0 <= score <= 100:
                    scores.append(score); break
                print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a number.")
    students.append((name, scores))
    print(f"Added {name}.")

def display_all(students):
    if not students:
        print("No students yet."); return
    for name, scores in students:
        avg = sum(scores) / 3
        print(f"{name}: {scores} Average: {avg:.2f} Grade: {letter_grade(avg)}")

def search_student(students):
    name = input("Search name: ").strip().lower()
    for n, scores in students:
        if n.lower() == name:
            avg = sum(scores) / 3
            print(f"{n}: {scores} Average: {avg:.2f} Grade: {letter_grade(avg)}")
            return
    print("Student not found.")

def class_statistics(students):
    if not students:
        print("No students yet."); return
    avgs = [sum(s)/3 for _, s in students]
    print(f"Students: {len(students)}")
    print(f"Class average: {sum(avgs)/len(avgs):.2f}")
    print(f"Highest average: {max(avgs):.2f}")
    print(f"Lowest average: {min(avgs):.2f}")

def main():
    students = load_students()
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by name")
        print("4. Class statistics")
        print("5. Save and exit (or press ESC then Enter)")
        choice = input("Choose an option: ").strip()
        if choice == '\x1b' or choice == '5':
            save_students(students)
            print("Saved to students.txt. Goodbye!")
            break
        elif choice == '1': add_student(students)
        elif choice == '2': display_all(students)
        elif choice == '3': search_student(students)
        elif choice == '4': class_statistics(students)
        else: print("Invalid choice. Enter 1-5.")

if __name__ == '__main__':
    main()
