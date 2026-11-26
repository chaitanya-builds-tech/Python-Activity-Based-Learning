print("STUDENT PERFORMANCE TREND")
count_text = input("Number of students: ").strip()
while not count_text.isdecimal() or len(count_text) > 9 or int(count_text) < 1 or int(count_text) > 30:
    print("Invalid input: enter a whole number from 1 to 30.")
    count_text = input("Number of students: ").strip()
count = int(count_text)
subjects = ["Python", "Mathematics", "English"]
for student in range(count):
    name = input("Student name: ").strip()
    while name == "":
        print("Invalid input: name cannot be empty.")
        name = input("Student name: ").strip()
    previous_marks = []
    current_marks = []
    for subject in subjects:
        print("Subject:", subject)
        previous_text = input("Previous marks: ").strip()
        while not previous_text.isdecimal() or len(previous_text) > 9 or int(previous_text) < 0 or int(previous_text) > 100:
            print("Invalid input: enter a whole number from 0 to 100.")
            previous_text = input("Previous marks: ").strip()
        previous = int(previous_text)
        current_text = input("Current marks: ").strip()
        while not current_text.isdecimal() or len(current_text) > 9 or int(current_text) < 0 or int(current_text) > 100:
            print("Invalid input: enter a whole number from 0 to 100.")
            current_text = input("Current marks: ").strip()
        current = int(current_text)
        previous_marks.append(previous)
        current_marks.append(current)
    previous_total = 0
    current_total = 0
    print("Student:", name)
    for index in range(3):
        change = current_marks[index] - previous_marks[index]
        if change > 0:
            print(subjects[index], "Improvement:", change)
        elif change < 0:
            print(subjects[index], "Decline:", -change)
        else:
            print(subjects[index], "No change")
        if current_marks[index] < 40:
            print("Weak subject:", subjects[index])
        if previous_marks[index] < 40 and current_marks[index] < 40:
            print("Consistently weak subject:", subjects[index])
        previous_total = previous_total + previous_marks[index]
        current_total = current_total + current_marks[index]
    previous_average = previous_total / 3
    current_average = current_total / 3
    average_change = (current_total - previous_total) / 3
    print("Previous average:", previous_average)
    print("Current average:", current_average)
    print("Average change:", average_change)
    if average_change >= 5:
        print("Classification: Improving")
    elif average_change <= -5:
        print("Classification: Declining")
    else:
        print("Classification: Stable")
