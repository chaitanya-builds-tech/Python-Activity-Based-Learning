# Objectives and assumptions

## Objectives

- Maintain a running balance.
- Apply transaction and daily withdrawal limits.
- Summarise accepted deposits, withdrawals and rejections.

## Assumptions

Whole rupees only. Initial balance 0–1000000; 1–50 transactions; amount 1–1000000. Per-withdrawal limit 10000 and total withdrawal limit 20000 for this simulated day. Deposits do not reset the daily withdrawal total. Unknown types and invalid amounts consume one transaction slot and are rejected; an invalid initial balance or transaction count is requested again. These limits are example policies.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
