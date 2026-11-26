# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Valid catalogue | 2 ⏎ P1 ⏎ 100 ⏎ 10 ⏎ P2 ⏎ 50 ⏎ 3 | Total inventory value: 1150; Replenishment required: P2; Valid records: 2 | PASS |
| Replenishment boundary | 1 ⏎ P ⏎ 1 ⏎ 5 | Total inventory value: 5; Valid records: 1 | PASS |
| Zero stock | 1 ⏎ P ⏎ 1 ⏎ 0 | Total inventory value: 0; Replenishment required: P | PASS |
| All field errors | 1 ⏎ (empty) ⏎ 0 ⏎ -1 | product ID is empty; Invalid: price; Invalid: quantity; Invalid records: 1 | PASS |
| Duplicate accepted ID | 2 ⏎ P ⏎ 10 ⏎ 5 ⏎ P ⏎ 20 ⏎ 6 | duplicate accepted product ID; Total inventory value: 50; Invalid records: 1 | PASS |
| Invalid record does not reserve ID | 2 ⏎ P ⏎ abc ⏎ 5 ⏎ P ⏎ 10 ⏎ 5 | Valid records: 1; Invalid records: 1; Total inventory value: 50 | PASS |
