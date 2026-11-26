# Objectives and assumptions

## Objectives

- Recognise uppercase, lowercase, digit and special characters.
- Detect runs of repeated characters.
- Explain all failed policy conditions.

## Assumptions

Example policy: at least 8 characters; at least one ASCII uppercase letter, lowercase letter, digit and symbol from !@#$%^&*; no three identical consecutive characters; no case-insensitive substring password, admin or 1234; no whitespace. Other characters may appear but do not satisfy an ASCII category. This is a classroom policy, not an official security standard. Passwords are evaluated once and are not stored.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
