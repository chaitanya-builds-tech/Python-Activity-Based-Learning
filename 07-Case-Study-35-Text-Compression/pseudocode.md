# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'TEXT COMPRESSION USING CHARACTER RUNS'
SET text TO READ('Text: ')
SET encoded TO ''
IF LENGTH(text) > 0 THEN
    SET current TO text[0]
    SET count TO 1
    FOR EACH index IN INDEX_RANGE(1, LENGTH(text))
        IF text[index] = current THEN
            SET count TO (count + 1)
        ELSE
            SET encoded TO ((encoded + current) + TO_TEXT(count))
            SET current TO text[index]
            SET count TO 1
        END IF
    END FOR
    SET encoded TO ((encoded + current) + TO_TEXT(count))
END IF
OUTPUT 'Encoded text:', encoded
OUTPUT 'Original length:', LENGTH(text)
OUTPUT 'Encoded length:', LENGTH(encoded)
IF LENGTH(encoded) < LENGTH(text) THEN
    OUTPUT 'Compression is beneficial.'
    OUTPUT 'Characters saved:', (LENGTH(text) - LENGTH(encoded))
ELSE
    OUTPUT 'Compression is not beneficial.'
END IF
END
```
