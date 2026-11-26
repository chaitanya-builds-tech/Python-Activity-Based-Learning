# Objectives and assumptions

## Objectives

- Build an immutable catalogue of product tuples.
- Unpack each record into ID, price and quantity.
- Exclude invalid records and total valid inventory value.

## Assumptions

1–50 records. Each record is a tuple of three raw strings (ID, price, quantity), unpacked during audit. IDs are nonempty and case-sensitive; a previously accepted ID makes a later otherwise-valid record a duplicate. Price is a positive whole number of rupees up to 1000000; quantity is 0–1000000. Invalid records are reported and excluded. Quantity below 5 requires replenishment. Tuple concatenation builds the outer catalogue; validation does not mutate a tuple. Example replenishment policy.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
