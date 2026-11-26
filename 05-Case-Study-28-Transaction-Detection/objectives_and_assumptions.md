# Objectives and assumptions

## Objectives

- Use parallel lists for transaction data.
- Search earlier IDs to detect duplicates.
- Report threshold violations and every suspicious record.

## Assumptions

1–50 records, nonempty case-sensitive IDs, whole-rupee amounts 1–1000000. Every occurrence after the first occurrence of an ID is a duplicate, regardless of amount; earlier records are not retroactively flagged. Amount strictly greater than 50000 is suspicious. One record can have both reasons but counts once. Threshold is an example policy.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
