# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'ATM TRANSACTION SEQUENCE'
SET balance_text TO TRIM(READ('Initial balance (rupees): '))
WHILE (NOT IS_DECIMAL_TEXT(balance_text) OR LENGTH(balance_text) > 9 OR TO_INTEGER(balance_text) < 0 OR TO_INTEGER(balance_text) > 1000000)
    OUTPUT 'Invalid input: enter a whole number from 0 to 1000000.'
    SET balance_text TO TRIM(READ('Initial balance (rupees): '))
END WHILE
SET balance TO TO_INTEGER(balance_text)
SET count_text TO TRIM(READ('Number of transactions: '))
WHILE (NOT IS_DECIMAL_TEXT(count_text) OR LENGTH(count_text) > 9 OR TO_INTEGER(count_text) < 1 OR TO_INTEGER(count_text) > 50)
    OUTPUT 'Invalid input: enter a whole number from 1 to 50.'
    SET count_text TO TRIM(READ('Number of transactions: '))
END WHILE
SET count TO TO_INTEGER(count_text)
SET deposited TO 0
SET withdrawn TO 0
SET accepted TO 0
SET rejected TO 0
FOR EACH index IN INDEX_RANGE(count)
    OUTPUT 'Transaction', (index + 1)
    SET kind TO UPPERCASE(TRIM(READ('Type (D deposit / W withdraw): ')))
    SET amount_text TO TRIM(READ('Amount (whole rupees): '))
    IF (kind != 'D' AND kind != 'W') THEN
        OUTPUT 'Rejected: unknown transaction type.'
        SET rejected TO (rejected + 1)
    ELSE
        IF (NOT IS_DECIMAL_TEXT(amount_text) OR LENGTH(amount_text) > 9 OR TO_INTEGER(amount_text) < 1 OR TO_INTEGER(amount_text) > 1000000) THEN
            OUTPUT 'Rejected: amount must be a whole number from 1 to 1000000.'
            SET rejected TO (rejected + 1)
        ELSE
            SET amount TO TO_INTEGER(amount_text)
            IF kind = 'D' THEN
                SET balance TO (balance + amount)
                SET deposited TO (deposited + amount)
                SET accepted TO (accepted + 1)
                OUTPUT 'Deposit accepted. Balance:', balance
            ELSE
                IF amount > 10000 THEN
                    OUTPUT 'Rejected: per-withdrawal limit is 10000.'
                    SET rejected TO (rejected + 1)
                ELSE
                    IF (withdrawn + amount) > 20000 THEN
                        OUTPUT 'Rejected: daily withdrawal limit is 20000.'
                        SET rejected TO (rejected + 1)
                    ELSE
                        IF amount > balance THEN
                            OUTPUT 'Rejected: insufficient balance.'
                            SET rejected TO (rejected + 1)
                        ELSE
                            SET balance TO (balance - amount)
                            SET withdrawn TO (withdrawn + amount)
                            SET accepted TO (accepted + 1)
                            OUTPUT 'Withdrawal accepted. Balance:', balance
                        END IF
                    END IF
                END IF
            END IF
        END IF
    END IF
END FOR
OUTPUT 'Final balance:', balance
OUTPUT 'Total deposited:', deposited
OUTPUT 'Total withdrawn:', withdrawn
OUTPUT 'Accepted transactions:', accepted
OUTPUT 'Rejected transactions:', rejected
END
```
