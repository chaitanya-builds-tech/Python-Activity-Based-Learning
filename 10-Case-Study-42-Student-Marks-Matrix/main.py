print("STUDENT MARKS MATRIX ANALYSIS")
students_text = input("Number of students: ").strip()
while not students_text.isdecimal() or len(students_text) > 9 or int(students_text) < 1 or int(students_text) > 30:
    print("Invalid input: enter a whole number from 1 to 30.")
    students_text = input("Number of students: ").strip()
students = int(students_text)
subjects_text = input("Number of subjects: ").strip()
while not subjects_text.isdecimal() or len(subjects_text) > 9 or int(subjects_text) < 1 or int(subjects_text) > 10:
    print("Invalid input: enter a whole number from 1 to 10.")
    subjects_text = input("Number of subjects: ").strip()
subjects = int(subjects_text)
marks = []
for student in range(students):
    row = []
    for subject in range(subjects):
        print("Student", student + 1, "Subject", subject + 1)
        mark_text = input("Marks (out of 100): ").strip()
        while not mark_text.isdecimal() or len(mark_text) > 9 or int(mark_text) < 0 or int(mark_text) > 100:
            print("Invalid input: enter a whole number from 0 to 100.")
            mark_text = input("Marks (out of 100): ").strip()
        mark = int(mark_text)
        row.append(mark)
    marks.append(row)
totals = []
for student in range(students):
    total = 0
    highest = marks[student][0]
    lowest = marks[student][0]
    for mark in marks[student]:
        total = total + mark
        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark
    totals.append(total)
    print("Student:", student + 1, "Total:", total, "Average:", total / subjects, "Highest:", highest, "Lowest:", lowest)
top_total = totals[0]
for total in totals:
    if total > top_total:
        top_total = total
for student in range(students):
    if totals[student] == top_total:
        print("Top performer: Student", student + 1, "Total:", top_total)
for subject in range(subjects):
    total = 0
    highest = marks[0][subject]
    lowest = marks[0][subject]
    for student in range(students):
        mark = marks[student][subject]
        total = total + mark
        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark
    average = total / students
    print("Subject:", subject + 1, "Total:", total, "Average:", average, "Highest:", highest, "Lowest:", lowest)
    if average < 40:
        print("Low-average subject:", subject + 1)
