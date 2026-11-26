# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'EXAMINATION ELIGIBILITY'
SET attendance_text TO TRIM(READ('Attendance percentage: '))
WHILE (NOT IS_DECIMAL_TEXT(attendance_text) OR LENGTH(attendance_text) > 9 OR TO_INTEGER(attendance_text) < 0 OR TO_INTEGER(attendance_text) > 100)
    OUTPUT 'Invalid input: enter a whole number from 0 to 100.'
    SET attendance_text TO TRIM(READ('Attendance percentage: '))
END WHILE
SET attendance TO TO_INTEGER(attendance_text)
SET labs_text TO TRIM(READ('Completed laboratories (out of 10): '))
WHILE (NOT IS_DECIMAL_TEXT(labs_text) OR LENGTH(labs_text) > 9 OR TO_INTEGER(labs_text) < 0 OR TO_INTEGER(labs_text) > 10)
    OUTPUT 'Invalid input: enter a whole number from 0 to 10.'
    SET labs_text TO TRIM(READ('Completed laboratories (out of 10): '))
END WHILE
SET labs TO TO_INTEGER(labs_text)
SET internal_text TO TRIM(READ('Internal marks (out of 40): '))
WHILE (NOT IS_DECIMAL_TEXT(internal_text) OR LENGTH(internal_text) > 9 OR TO_INTEGER(internal_text) < 0 OR TO_INTEGER(internal_text) > 40)
    OUTPUT 'Invalid input: enter a whole number from 0 to 40.'
    SET internal_text TO TRIM(READ('Internal marks (out of 40): '))
END WHILE
SET internal TO TO_INTEGER(internal_text)
SET fees_text TO TRIM(READ('Outstanding fees (rupees): '))
WHILE (NOT IS_DECIMAL_TEXT(fees_text) OR LENGTH(fees_text) > 9 OR TO_INTEGER(fees_text) < 0 OR TO_INTEGER(fees_text) > 1000000)
    OUTPUT 'Invalid input: enter a whole number from 0 to 1000000.'
    SET fees_text TO TRIM(READ('Outstanding fees (rupees): '))
END WHILE
SET fees TO TO_INTEGER(fees_text)
SET unmet TO 0
IF attendance < 75 THEN
    OUTPUT 'Unmet: attendance must be at least 75%.'
    SET unmet TO (unmet + 1)
END IF
IF labs < 10 THEN
    OUTPUT 'Unmet: all 10 laboratories must be complete.'
    SET unmet TO (unmet + 1)
END IF
IF internal < 20 THEN
    OUTPUT 'Unmet: internal marks must be at least 20/40.'
    SET unmet TO (unmet + 1)
END IF
IF fees > 0 THEN
    OUTPUT 'Unmet: outstanding fees must be cleared.'
    SET unmet TO (unmet + 1)
END IF
IF unmet = 0 THEN
    OUTPUT 'Final status: Eligible'
ELSE
    OUTPUT 'Unmet requirements:', unmet
    OUTPUT 'Final status: Not eligible'
END IF
END
```
