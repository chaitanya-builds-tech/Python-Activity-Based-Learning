# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'PASSWORD POLICY VALIDATION'
SET password TO READ('Password to evaluate: ')
SET upper TO FALSE
SET lower TO FALSE
SET digit TO FALSE
SET special TO FALSE
SET whitespace TO FALSE
SET repeated TO FALSE
SET previous TO ''
SET run TO 0
FOR EACH character IN password
    IF character IN 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' THEN
        SET upper TO TRUE
    END IF
    IF character IN 'abcdefghijklmnopqrstuvwxyz' THEN
        SET lower TO TRUE
    END IF
    IF character IN '0123456789' THEN
        SET digit TO TRUE
    END IF
    IF character IN '!@#$%^&*' THEN
        SET special TO TRUE
    END IF
    IF IS_WHITESPACE(character) THEN
        SET whitespace TO TRUE
    END IF
    IF character = previous THEN
        SET run TO (run + 1)
    ELSE
        SET run TO 1
    END IF
    IF run >= 3 THEN
        SET repeated TO TRUE
    END IF
    SET previous TO character
END FOR
SET failures TO 0
IF LENGTH(password) < 8 THEN
    OUTPUT 'Failed: minimum length is 8.'
    SET failures TO (failures + 1)
END IF
IF NOT upper THEN
    OUTPUT 'Failed: uppercase letter required.'
    SET failures TO (failures + 1)
END IF
IF NOT lower THEN
    OUTPUT 'Failed: lowercase letter required.'
    SET failures TO (failures + 1)
END IF
IF NOT digit THEN
    OUTPUT 'Failed: digit required.'
    SET failures TO (failures + 1)
END IF
IF NOT special THEN
    OUTPUT 'Failed: symbol from !@#$%^&* required.'
    SET failures TO (failures + 1)
END IF
IF repeated THEN
    OUTPUT 'Failed: three identical consecutive characters.'
    SET failures TO (failures + 1)
END IF
IF whitespace THEN
    OUTPUT 'Failed: whitespace is not allowed.'
    SET failures TO (failures + 1)
END IF
FOR EACH prohibited IN ('password', 'admin', '1234')
    IF prohibited IN LOWERCASE(password) THEN
        OUTPUT 'Failed: prohibited substring:', prohibited
        SET failures TO (failures + 1)
    END IF
END FOR
IF failures = 0 THEN
    OUTPUT 'Password status: Valid'
ELSE
    OUTPUT 'Failed conditions:', failures
    OUTPUT 'Password status: Invalid'
END IF
END
```
