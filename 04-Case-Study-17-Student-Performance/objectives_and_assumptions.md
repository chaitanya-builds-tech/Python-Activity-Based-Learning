# Objectives and assumptions

## Objectives

- Compare two examinations for multiple students.
- Distinguish improvements, declines and unchanged scores.
- Identify consistently weak subjects across examinations, distinguish latest weaknesses, and classify each overall trend.

## Assumptions

1–30 students, three fixed subjects (Python, Mathematics, English), integer scores 0–100. Two examinations (previous and current) are compared; two is the minimum multiple-examination dataset. A latest score below 40 is weak. A subject is consistently weak only when its scores in BOTH examinations are below 40. A score of exactly 40 is not weak. This is an explicit classroom definition of consistency because the PDF supplies no numerical definition. Overall average change at least +5 is Improving, at most -5 is Declining, otherwise Stable. Classification uses overall change even when a subject is weak. Student names must not be empty. These are demonstration criteria.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
