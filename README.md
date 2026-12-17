# CIS261 Week 10 Lab: Vibe Coding - Student Grade Calculator

**Student:** Dara Wright
**Course:** CIS261
**Assignment:** Week 10 Lab: Vibe Coding

## About this project

This repository contains a Student Grade Calculator written in Python. The
program stores each student's name, student ID, and three test scores,
calculates the average and letter grade, and saves the data so it is still
there the next time the program runs.

## Features

- Add a student with a validated name, student ID, and three test scores
  (each score must be between 0 and 100)
- Automatic average and letter grade
  (A 90-100, B 80-89, C 70-79, D 60-69, F below 60)
- Display all students in a formatted table
- Search for a student by name (not case-sensitive)
- Class statistics: number of students, class average, highest average,
  and lowest average
- Saves to `student_grades.txt` in pipe-delimited format
  (`name|student_id|test1|test2|test3|average|grade`) and loads the data
  again on startup
- Press ESC (then Enter) or choose option 5 to save and exit
- Organized into functions, with input validation and file error handling

## How to run

```bash
python3 CIS261_WK10_VIBE.py
```

Then choose from the menu: 1 Add student, 2 Display all students,
3 Search by name, 4 Class statistics, 5 Save and exit.

## VIBE process

I used AI-assisted (VIBE) coding to build this program. The prompt I worked
from was:

> Create a Student Grade Calculator in Python that stores each student's
> name, student ID, and three test scores; calculates the average and letter
> grade; lets the user add students, display all students in a formatted
> table, search by name, and view class statistics; saves the data to
> student_grades.txt and loads it again when the program starts; validates
> all input; and exits when the user presses ESC.

The AI generated the menu-driven structure, the separate functions for
adding, displaying, searching, statistics, saving, and loading, and the
input-validation loops. I reviewed the result against the lab guide,
confirmed the letter-grade cutoffs and two-decimal averages, checked the
pipe-delimited save format, and made sure invalid names, IDs, and scores are
rejected with clear messages instead of crashing the program.

## Testing

I tested the program with the guide's test students:

| Name | Student ID | Test 1 | Test 2 | Test 3 | Average | Grade |
| --- | --- | --- | --- | --- | --- | --- |
| Alice Johnson | S1001 | 95 | 88 | 92 | 91.67 | A |
| Bob Smith | S1002 | 78 | 82 | 75 | 78.33 | C |
| Jamie Smith | S1003 | 65 | 98 | 75 | 79.33 | C |

Testing covered adding all three students, displaying the formatted table,
searching for an existing name, searching for a name that does not exist
("Student not found."), class statistics (class average 83.11, highest
91.67, lowest 78.33), saving and exiting, pressing ESC to exit, and
restarting the program to confirm the students loaded back from
`student_grades.txt`.

## Files

- `CIS261_WK10_VIBE.py` - the Student Grade Calculator program
- `student_grades.txt` - saved student data created by the program
- `VIBE.py` - first Python file created to verify the workspace
