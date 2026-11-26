# Algorithm

1. Start.
2. Read a valid day count. For each day read valid prepared meals and served meals between zero and prepared, storing them in two lists.
3. Initialise total prepared, total leftover and excessive-day count to zero.
4. For each day subtract served from prepared. If prepared is zero use 0%; otherwise calculate leftover times 100 divided by prepared.
5. Print leftover and percentage. Flag a percentage strictly above 10 and increase the excessive-day count; accumulate totals.
6. If total prepared is zero set overall percentage to zero; otherwise divide total leftover times 100 by total prepared. Print totals, overall percentage and excessive-day count.
7. End.
