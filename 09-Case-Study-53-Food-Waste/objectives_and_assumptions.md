# Objectives and assumptions

## Objectives

- Store daily prepared and served counts in lists.
- Handle zero prepared meals without division by zero.
- Report daily waste and a weighted overall waste percentage.

## Assumptions

1–31 days; 0–100000 meals prepared per day; served count must be between zero and that day’s prepared count. Leftover meals are treated as waste in this simplified model. Daily waste strictly above 10% is excessive; exactly 10% is acceptable. A day with no preparation and no service has 0% waste. Overall percentage equals total leftover divided by total prepared, not the average of daily percentages. These are demonstration assumptions.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
