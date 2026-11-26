# Algorithm

1. Start.
2. Read and validate initial balance and number of transactions. Set deposited, withdrawn, accepted and rejected totals to zero.
3. For each transaction, read type D or W and an amount as text.
4. Reject an unknown type or an amount that is not a whole number from 1 to 1000000.
5. For a deposit, add the amount to the balance and deposited total; increase accepted count.
6. For a withdrawal, check the per-transaction limit, daily total limit and sufficient balance in that order. Reject on the first failing check; otherwise subtract the amount and update withdrawn and accepted totals.
7. After all transactions, print final balance, deposited and withdrawn totals, and accepted and rejected counts.
8. End.
