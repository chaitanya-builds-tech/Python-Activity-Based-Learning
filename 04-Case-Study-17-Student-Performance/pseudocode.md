# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'STUDENT PERFORMANCE TREND'
SET count_text TO TRIM(READ('Number of students: '))
WHILE (NOT IS_DECIMAL_TEXT(count_text) OR LENGTH(count_text) > 9 OR TO_INTEGER(count_text) < 1 OR TO_INTEGER(count_text) > 30)
    OUTPUT 'Invalid input: enter a whole number from 1 to 30.'
    SET count_text TO TRIM(READ('Number of students: '))
END WHILE
SET count TO TO_INTEGER(count_text)
SET subjects TO ['Python', 'Mathematics', 'English']
FOR EACH student IN INDEX_RANGE(count)
    SET name TO TRIM(READ('Student name: '))
    WHILE name = ''
        OUTPUT 'Invalid input: name cannot be empty.'
        SET name TO TRIM(READ('Student name: '))
    END WHILE
    SET previous_marks TO []
    SET current_marks TO []
    FOR EACH subject IN subjects
        OUTPUT 'Subject:', subject
        SET previous_text TO TRIM(READ('Previous marks: '))
        WHILE (NOT IS_DECIMAL_TEXT(previous_text) OR LENGTH(previous_text) > 9 OR TO_INTEGER(previous_text) < 0 OR TO_INTEGER(previous_text) > 100)
            OUTPUT 'Invalid input: enter a whole number from 0 to 100.'
            SET previous_text TO TRIM(READ('Previous marks: '))
        END WHILE
        SET previous TO TO_INTEGER(previous_text)
        SET current_text TO TRIM(READ('Current marks: '))
        WHILE (NOT IS_DECIMAL_TEXT(current_text) OR LENGTH(current_text) > 9 OR TO_INTEGER(current_text) < 0 OR TO_INTEGER(current_text) > 100)
            OUTPUT 'Invalid input: enter a whole number from 0 to 100.'
            SET current_text TO TRIM(READ('Current marks: '))
        END WHILE
        SET current TO TO_INTEGER(current_text)
        APPEND previous TO previous_marks
        APPEND current TO current_marks
    END FOR
    SET previous_total TO 0
    SET current_total TO 0
    OUTPUT 'Student:', name
    FOR EACH index IN INDEX_RANGE(3)
        SET change TO (current_marks[index] - previous_marks[index])
        IF change > 0 THEN
            OUTPUT subjects[index], 'Improvement:', change
        ELSE
            IF change < 0 THEN
                OUTPUT subjects[index], 'Decline:', -change
            ELSE
                OUTPUT subjects[index], 'No change'
            END IF
        END IF
        IF current_marks[index] < 40 THEN
            OUTPUT 'Weak subject:', subjects[index]
        END IF
        IF previous_marks[index] < 40 AND current_marks[index] < 40 THEN
            OUTPUT 'Consistently weak subject:', subjects[index]
        END IF
        SET previous_total TO (previous_total + previous_marks[index])
        SET current_total TO (current_total + current_marks[index])
    END FOR
    SET previous_average TO (previous_total / 3)
    SET current_average TO (current_total / 3)
    SET average_change TO ((current_total - previous_total) / 3)
    OUTPUT 'Previous average:', previous_average
    OUTPUT 'Current average:', current_average
    OUTPUT 'Average change:', average_change
    IF average_change >= 5 THEN
        OUTPUT 'Classification: Improving'
    ELSE
        IF average_change <= -5 THEN
            OUTPUT 'Classification: Declining'
        ELSE
            OUTPUT 'Classification: Stable'
        END IF
    END IF
END FOR
END
```
