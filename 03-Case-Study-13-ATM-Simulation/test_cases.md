# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Deposit and withdrawal | 5000 ⏎ 2 ⏎ D ⏎ 1000 ⏎ W ⏎ 2000 | Final balance: 4000; Accepted transactions: 2 | PASS |
| Exact withdrawal and daily boundaries | 30000 ⏎ 3 ⏎ W ⏎ 10000 ⏎ W ⏎ 10000 ⏎ W ⏎ 1 | Final balance: 10000; daily withdrawal limit; Rejected transactions: 1 | PASS |
| Insufficient balance | 0 ⏎ 1 ⏎ W ⏎ 1 | insufficient balance; Final balance: 0 | PASS |
| Per-withdrawal limit | 30000 ⏎ 1 ⏎ W ⏎ 10001 | per-withdrawal limit; Final balance: 30000 | PASS |
| Invalid type and amounts | 100 ⏎ 4 ⏎ X ⏎ 20 ⏎ D ⏎ abc ⏎ W ⏎ 0 ⏎ D ⏎ -1 | Rejected transactions: 4; Final balance: 100 | PASS |
| Invalid setup recovered | bad ⏎ 100 ⏎ 0 ⏎ 1 ⏎ W ⏎ 100 | Invalid input:; Final balance: 0; Accepted transactions: 1 | PASS |
