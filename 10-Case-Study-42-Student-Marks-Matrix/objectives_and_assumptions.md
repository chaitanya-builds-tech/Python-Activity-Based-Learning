# Objectives and assumptions

## Objectives

- Build a rectangular nested list of valid marks.
- Calculate totals, averages, highest and lowest marks by row and column.
- Report every tied top student and weak subject average.

## Assumptions

1–30 students and 1–10 subjects. Marks are integers 0–100; students and subjects are numbered from one. Each student has the same subjects and maximum marks, so top performers have the largest row total. All ties are reported. Subject average below 40 is low; exactly 40 is acceptable. This is a sample academic threshold.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
