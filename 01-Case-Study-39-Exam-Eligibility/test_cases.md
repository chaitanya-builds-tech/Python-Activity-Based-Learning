# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Normal eligible | 90 ⏎ 10 ⏎ 30 ⏎ 0 | Final status: Eligible | PASS |
| Exact eligibility boundary | 75 ⏎ 10 ⏎ 20 ⏎ 0 | Final status: Eligible | PASS |
| All requirements fail | 74 ⏎ 9 ⏎ 19 ⏎ 1 | Unmet requirements: 4; Final status: Not eligible | PASS |
| Only fees fail | 100 ⏎ 10 ⏎ 40 ⏎ 100 | Unmet requirements: 1; Unmet: outstanding fees | PASS |
| Invalid numeric inputs then recovery | abc ⏎ 101 ⏎ 75 ⏎ 11 ⏎ 10 ⏎ -1 ⏎ 20 ⏎ -2 ⏎ 0 | Invalid input:; Final status: Eligible | PASS |
