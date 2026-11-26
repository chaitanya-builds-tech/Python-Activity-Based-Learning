# Algorithm

1. Start.
2. Read a valid transaction count; create ID and amount lists.
3. For each record, request a nonempty ID and a valid amount; append both to the lists.
4. For each list position, search only earlier positions for an equal ID and build a duplicate reason if found.
5. If the amount exceeds 50000, append a threshold reason. Store each suspicious record as a nested list containing its 1-based position, ID, amount and reasons.
6. Print suspicious records in original order and their total count.
7. End.
