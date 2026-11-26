# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'EXAMINATION ANSWER EVALUATION'
SET key_valid TO FALSE
WHILE NOT key_valid
    SET answer_key TO UPPERCASE(TRIM(READ('Answer key (A-D, 1-50 questions): ')))
    SET key_valid TO (LENGTH(answer_key) >= 1 AND LENGTH(answer_key) <= 50)
    FOR EACH answer IN answer_key
        IF answer NOT IN 'ABCD' THEN
            SET key_valid TO FALSE
        END IF
    END FOR
    IF NOT key_valid THEN
        OUTPUT 'Invalid key: use 1-50 letters A-D.'
    END IF
END WHILE
SET count_text TO TRIM(READ('Number of students: '))
WHILE (NOT IS_DECIMAL_TEXT(count_text) OR LENGTH(count_text) > 9 OR TO_INTEGER(count_text) < 1 OR TO_INTEGER(count_text) > 30)
    OUTPUT 'Invalid input: enter a whole number from 1 to 30.'
    SET count_text TO TRIM(READ('Number of students: '))
END WHILE
SET count TO TO_INTEGER(count_text)
FOR EACH student IN INDEX_RANGE(count)
    SET name TO TRIM(READ('Student name: '))
    WHILE name = ''
        OUTPUT 'Invalid input: name cannot be empty.'
        SET name TO TRIM(READ('Student name: '))
    END WHILE
    SET answers_valid TO FALSE
    WHILE NOT answers_valid
        SET answers TO UPPERCASE(TRIM(READ('Answers (A-D, - for unanswered): ')))
        SET answers_valid TO LENGTH(answers) = LENGTH(answer_key)
        FOR EACH answer IN answers
            IF answer NOT IN 'ABCD-' THEN
                SET answers_valid TO FALSE
            END IF
        END FOR
        IF NOT answers_valid THEN
            OUTPUT 'Invalid answers: match key length and use only A-D or -.'
        END IF
    END WHILE
    SET correct TO 0
    SET incorrect TO 0
    SET unanswered TO 0
    FOR EACH index IN INDEX_RANGE(LENGTH(answer_key))
        IF answers[index] = '-' THEN
            SET unanswered TO (unanswered + 1)
        ELSE
            IF answers[index] = answer_key[index] THEN
                SET correct TO (correct + 1)
            ELSE
                SET incorrect TO (incorrect + 1)
            END IF
        END IF
    END FOR
    SET score TO ((correct * 4) - incorrect)
    OUTPUT 'Student:', name
    OUTPUT 'Correct:', correct
    OUTPUT 'Incorrect:', incorrect
    OUTPUT 'Unanswered:', unanswered
    OUTPUT 'Score:', score
    OUTPUT 'Maximum score:', (LENGTH(answer_key) * 4)
END FOR
END
```
