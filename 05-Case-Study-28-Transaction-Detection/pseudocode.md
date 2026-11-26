# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'REPEATED TRANSACTION DETECTION'
SET count_text TO TRIM(READ('Number of transactions: '))
WHILE (NOT IS_DECIMAL_TEXT(count_text) OR LENGTH(count_text) > 9 OR TO_INTEGER(count_text) < 1 OR TO_INTEGER(count_text) > 50)
    OUTPUT 'Invalid input: enter a whole number from 1 to 50.'
    SET count_text TO TRIM(READ('Number of transactions: '))
END WHILE
SET count TO TO_INTEGER(count_text)
SET transaction_ids TO []
SET amounts TO []
FOR EACH index IN INDEX_RANGE(count)
    OUTPUT 'Record', (index + 1)
    SET transaction_id TO TRIM(READ('Transaction ID: '))
    WHILE transaction_id = ''
        OUTPUT 'Invalid input: ID cannot be empty.'
        SET transaction_id TO TRIM(READ('Transaction ID: '))
    END WHILE
    SET amount_text TO TRIM(READ('Amount (rupees): '))
    WHILE (NOT IS_DECIMAL_TEXT(amount_text) OR LENGTH(amount_text) > 9 OR TO_INTEGER(amount_text) < 1 OR TO_INTEGER(amount_text) > 1000000)
        OUTPUT 'Invalid input: enter a whole number from 1 to 1000000.'
        SET amount_text TO TRIM(READ('Amount (rupees): '))
    END WHILE
    SET amount TO TO_INTEGER(amount_text)
    APPEND transaction_id TO transaction_ids
    APPEND amount TO amounts
END FOR
SET suspicious TO []
FOR EACH index IN INDEX_RANGE(count)
    SET duplicate TO FALSE
    FOR EACH earlier IN INDEX_RANGE(index)
        IF transaction_ids[index] = transaction_ids[earlier] THEN
            SET duplicate TO TRUE
        END IF
    END FOR
    SET reasons TO ''
    IF duplicate THEN
        SET reasons TO 'Repeated ID. '
    END IF
    IF amounts[index] > 50000 THEN
        SET reasons TO (reasons + 'Amount exceeds 50000.')
    END IF
    IF reasons != '' THEN
        APPEND [(index + 1), transaction_ids[index], amounts[index], TRIM(reasons)] TO suspicious
    END IF
END FOR
OUTPUT 'Suspicious transaction records:'
FOR EACH record IN suspicious
    OUTPUT 'Record:', record[0], 'ID:', record[1], 'Amount:', record[2], 'Reasons:', record[3]
END FOR
OUTPUT 'Suspicious count:', LENGTH(suspicious)
END
```
