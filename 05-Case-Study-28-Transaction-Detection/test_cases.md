# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Duplicates and high amounts | 4 ⏎ T1 ⏎ 100 ⏎ T2 ⏎ 60000 ⏎ T1 ⏎ 100 ⏎ T2 ⏎ 70000 | Suspicious count: 3; Repeated ID. Amount exceeds 50000. | PASS |
| Exact threshold | 1 ⏎ T1 ⏎ 50000 | Suspicious count: 0 | PASS |
| Just over threshold | 1 ⏎ T1 ⏎ 50001 | Amount exceeds 50000.; Suspicious count: 1 | PASS |
| Three occurrences counted once each | 3 ⏎ A ⏎ 1 ⏎ A ⏎ 2 ⏎ A ⏎ 3 | Suspicious count: 2 | PASS |
| Invalid setup and record recovered | 0 ⏎ 1 ⏎ (empty) ⏎ T ⏎ abc ⏎ 0 ⏎ 1 | ID cannot be empty; Invalid input:; Suspicious count: 0 | PASS |
| Case-sensitive IDs | 2 ⏎ A ⏎ 10 ⏎ a ⏎ 10 | Suspicious count: 0 | PASS |
