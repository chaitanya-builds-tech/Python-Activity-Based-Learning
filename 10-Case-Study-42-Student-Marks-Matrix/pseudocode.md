# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'STUDENT MARKS MATRIX ANALYSIS'
SET students_text TO TRIM(READ('Number of students: '))
WHILE (NOT IS_DECIMAL_TEXT(students_text) OR LENGTH(students_text) > 9 OR TO_INTEGER(students_text) < 1 OR TO_INTEGER(students_text) > 30)
    OUTPUT 'Invalid input: enter a whole number from 1 to 30.'
    SET students_text TO TRIM(READ('Number of students: '))
END WHILE
SET students TO TO_INTEGER(students_text)
SET subjects_text TO TRIM(READ('Number of subjects: '))
WHILE (NOT IS_DECIMAL_TEXT(subjects_text) OR LENGTH(subjects_text) > 9 OR TO_INTEGER(subjects_text) < 1 OR TO_INTEGER(subjects_text) > 10)
    OUTPUT 'Invalid input: enter a whole number from 1 to 10.'
    SET subjects_text TO TRIM(READ('Number of subjects: '))
END WHILE
SET subjects TO TO_INTEGER(subjects_text)
SET marks TO []
FOR EACH student IN INDEX_RANGE(students)
    SET row TO []
    FOR EACH subject IN INDEX_RANGE(subjects)
        OUTPUT 'Student', (student + 1), 'Subject', (subject + 1)
        SET mark_text TO TRIM(READ('Marks (out of 100): '))
        WHILE (NOT IS_DECIMAL_TEXT(mark_text) OR LENGTH(mark_text) > 9 OR TO_INTEGER(mark_text) < 0 OR TO_INTEGER(mark_text) > 100)
            OUTPUT 'Invalid input: enter a whole number from 0 to 100.'
            SET mark_text TO TRIM(READ('Marks (out of 100): '))
        END WHILE
        SET mark TO TO_INTEGER(mark_text)
        APPEND mark TO row
    END FOR
    APPEND row TO marks
END FOR
SET totals TO []
FOR EACH student IN INDEX_RANGE(students)
    SET total TO 0
    SET highest TO marks[student][0]
    SET lowest TO marks[student][0]
    FOR EACH mark IN marks[student]
        SET total TO (total + mark)
        IF mark > highest THEN
            SET highest TO mark
        END IF
        IF mark < lowest THEN
            SET lowest TO mark
        END IF
    END FOR
    APPEND total TO totals
    OUTPUT 'Student:', (student + 1), 'Total:', total, 'Average:', (total / subjects), 'Highest:', highest, 'Lowest:', lowest
END FOR
SET top_total TO totals[0]
FOR EACH total IN totals
    IF total > top_total THEN
        SET top_total TO total
    END IF
END FOR
FOR EACH student IN INDEX_RANGE(students)
    IF totals[student] = top_total THEN
        OUTPUT 'Top performer: Student', (student + 1), 'Total:', top_total
    END IF
END FOR
FOR EACH subject IN INDEX_RANGE(subjects)
    SET total TO 0
    SET highest TO marks[0][subject]
    SET lowest TO marks[0][subject]
    FOR EACH student IN INDEX_RANGE(students)
        SET mark TO marks[student][subject]
        SET total TO (total + mark)
        IF mark > highest THEN
            SET highest TO mark
        END IF
        IF mark < lowest THEN
            SET lowest TO mark
        END IF
    END FOR
    SET average TO (total / students)
    OUTPUT 'Subject:', (subject + 1), 'Total:', total, 'Average:', average, 'Highest:', highest, 'Lowest:', lowest
    IF average < 40 THEN
        OUTPUT 'Low-average subject:', (subject + 1)
    END IF
END FOR
END
```
