# Algorithm

1. Start.
2. Read an answer key, convert to uppercase and repeat until its length is 1–50 and every character is A–D.
3. Read a valid student count. For each student, request a nonempty name.
4. Read and uppercase the answer string. Repeat until length matches the key and all characters are A–D or a hyphen.
5. Initialise three counters. For each position, count hyphen as unanswered, a key match as correct, otherwise incorrect.
6. Calculate score as four times correct minus incorrect; print the student name, counters, score and maximum score.
7. End.
