print("EXAMINATION ANSWER EVALUATION")
key_valid = False
while not key_valid:
    answer_key = input("Answer key (A-D, 1-50 questions): ").strip().upper()
    key_valid = len(answer_key) >= 1 and len(answer_key) <= 50
    for answer in answer_key:
        if answer not in "ABCD":
            key_valid = False
    if not key_valid:
        print("Invalid key: use 1-50 letters A-D.")
count_text = input("Number of students: ").strip()
while not count_text.isdecimal() or len(count_text) > 9 or int(count_text) < 1 or int(count_text) > 30:
    print("Invalid input: enter a whole number from 1 to 30.")
    count_text = input("Number of students: ").strip()
count = int(count_text)
for student in range(count):
    name = input("Student name: ").strip()
    while name == "":
        print("Invalid input: name cannot be empty.")
        name = input("Student name: ").strip()
    answers_valid = False
    while not answers_valid:
        answers = input("Answers (A-D, - for unanswered): ").strip().upper()
        answers_valid = len(answers) == len(answer_key)
        for answer in answers:
            if answer not in "ABCD-":
                answers_valid = False
        if not answers_valid:
            print("Invalid answers: match key length and use only A-D or -.")
    correct = 0
    incorrect = 0
    unanswered = 0
    for index in range(len(answer_key)):
        if answers[index] == "-":
            unanswered = unanswered + 1
        elif answers[index] == answer_key[index]:
            correct = correct + 1
        else:
            incorrect = incorrect + 1
    score = correct * 4 - incorrect
    print("Student:", name)
    print("Correct:", correct)
    print("Incorrect:", incorrect)
    print("Unanswered:", unanswered)
    print("Score:", score)
    print("Maximum score:", len(answer_key) * 4)
