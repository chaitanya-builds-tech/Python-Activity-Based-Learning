# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'FOOD WASTE MONITORING'
SET days_text TO TRIM(READ('Number of days: '))
WHILE (NOT IS_DECIMAL_TEXT(days_text) OR LENGTH(days_text) > 9 OR TO_INTEGER(days_text) < 1 OR TO_INTEGER(days_text) > 31)
    OUTPUT 'Invalid input: enter a whole number from 1 to 31.'
    SET days_text TO TRIM(READ('Number of days: '))
END WHILE
SET days TO TO_INTEGER(days_text)
SET prepared_meals TO []
SET served_meals TO []
FOR EACH day IN INDEX_RANGE(days)
    OUTPUT 'Day', (day + 1)
    SET prepared_text TO TRIM(READ('Meals prepared: '))
    WHILE (NOT IS_DECIMAL_TEXT(prepared_text) OR LENGTH(prepared_text) > 9 OR TO_INTEGER(prepared_text) < 0 OR TO_INTEGER(prepared_text) > 100000)
        OUTPUT 'Invalid input: enter a whole number from 0 to 100000.'
        SET prepared_text TO TRIM(READ('Meals prepared: '))
    END WHILE
    SET prepared TO TO_INTEGER(prepared_text)
    SET served_text TO TRIM(READ('Meals served: '))
    WHILE (NOT IS_DECIMAL_TEXT(served_text) OR LENGTH(served_text) > 9 OR TO_INTEGER(served_text) < 0 OR TO_INTEGER(served_text) > prepared)
        OUTPUT 'Invalid input: served meals must be from 0 to', prepared
        SET served_text TO TRIM(READ('Meals served: '))
    END WHILE
    SET served TO TO_INTEGER(served_text)
    APPEND prepared TO prepared_meals
    APPEND served TO served_meals
END FOR
SET total_prepared TO 0
SET total_leftover TO 0
SET excessive_days TO 0
FOR EACH day IN INDEX_RANGE(days)
    SET leftover TO (prepared_meals[day] - served_meals[day])
    IF prepared_meals[day] = 0 THEN
        SET percentage TO 0.0
    ELSE
        SET percentage TO ((leftover * 100) / prepared_meals[day])
    END IF
    OUTPUT 'Day:', (day + 1), 'Leftover:', leftover, 'Waste percentage:', percentage
    IF percentage > 10 THEN
        OUTPUT 'Excessive waste: Day', (day + 1)
        SET excessive_days TO (excessive_days + 1)
    END IF
    SET total_prepared TO (total_prepared + prepared_meals[day])
    SET total_leftover TO (total_leftover + leftover)
END FOR
IF total_prepared = 0 THEN
    SET overall_percentage TO 0.0
ELSE
    SET overall_percentage TO ((total_leftover * 100) / total_prepared)
END IF
OUTPUT 'Total prepared:', total_prepared
OUTPUT 'Total leftover:', total_leftover
OUTPUT 'Overall waste percentage:', overall_percentage
OUTPUT 'Days above 10%:', excessive_days
END
```
