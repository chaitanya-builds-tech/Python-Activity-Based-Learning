# Pseudocode

Lists and strings use zero-based positions. INDEX_RANGE(n) produces positions 0 through n-1; INDEX_RANGE(a, b) produces a through b-1. AND and OR check conditions from left to right and stop as soon as the answer is known, so TO_INTEGER is used only after the text checks succeed. IS_DECIMAL_TEXT is false for empty text. Tuple concatenation joins tuples; APPEND adds a list item. READ displays its prompt and returns the entered text.

```text
START
OUTPUT 'TUPLE-BASED PRODUCT CATALOGUE AUDIT'
SET count_text TO TRIM(READ('Number of product records: '))
WHILE (NOT IS_DECIMAL_TEXT(count_text) OR LENGTH(count_text) > 9 OR TO_INTEGER(count_text) < 1 OR TO_INTEGER(count_text) > 50)
    OUTPUT 'Invalid input: enter a whole number from 1 to 50.'
    SET count_text TO TRIM(READ('Number of product records: '))
END WHILE
SET count TO TO_INTEGER(count_text)
SET catalogue TO ()
FOR EACH index IN INDEX_RANGE(count)
    OUTPUT 'Product record', (index + 1)
    SET product_id TO TRIM(READ('Product ID: '))
    SET price_text TO TRIM(READ('Unit price (whole rupees): '))
    SET quantity_text TO TRIM(READ('Quantity: '))
    SET catalogue TO (catalogue + ((product_id, price_text, quantity_text)))
END FOR
SET accepted_ids TO []
SET total_value TO 0
SET valid_count TO 0
SET invalid_count TO 0
FOR EACH index IN INDEX_RANGE(LENGTH(catalogue))
    SET (product_id, price_text, quantity_text) TO catalogue[index]
    SET valid TO TRUE
    OUTPUT 'Audit record', (index + 1)
    IF product_id = '' THEN
        OUTPUT 'Invalid: product ID is empty.'
        SET valid TO FALSE
    END IF
    IF product_id IN accepted_ids THEN
        OUTPUT 'Invalid: duplicate accepted product ID.'
        SET valid TO FALSE
    END IF
    IF (NOT IS_DECIMAL_TEXT(price_text) OR LENGTH(price_text) > 9 OR TO_INTEGER(price_text) < 1 OR TO_INTEGER(price_text) > 1000000) THEN
        OUTPUT 'Invalid: price must be a whole number from 1 to 1000000.'
        SET valid TO FALSE
    END IF
    IF (NOT IS_DECIMAL_TEXT(quantity_text) OR LENGTH(quantity_text) > 9 OR TO_INTEGER(quantity_text) < 0 OR TO_INTEGER(quantity_text) > 1000000) THEN
        OUTPUT 'Invalid: quantity must be a whole number from 0 to 1000000.'
        SET valid TO FALSE
    END IF
    IF valid THEN
        SET price TO TO_INTEGER(price_text)
        SET quantity TO TO_INTEGER(quantity_text)
        SET value TO (price * quantity)
        SET total_value TO (total_value + value)
        SET valid_count TO (valid_count + 1)
        APPEND product_id TO accepted_ids
        OUTPUT 'Product:', product_id, 'Inventory value:', value
        IF quantity < 5 THEN
            OUTPUT 'Replenishment required:', product_id
        END IF
    ELSE
        SET invalid_count TO (invalid_count + 1)
    END IF
END FOR
OUTPUT 'Valid records:', valid_count
OUTPUT 'Invalid records:', invalid_count
OUTPUT 'Total inventory value:', total_value
END
```
