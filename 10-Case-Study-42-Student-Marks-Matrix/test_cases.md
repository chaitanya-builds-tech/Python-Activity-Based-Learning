# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Normal matrix | 2 ⏎ 3 ⏎ 80 ⏎ 30 ⏎ 70 ⏎ 90 ⏎ 40 ⏎ 60 | Student: 1 Total: 180 Average: 60.0 Highest: 80 Lowest: 30; Top performer: Student 2 Total: 190; Subject: 2 Total: 70 Average: 35.0; Low-average subject: 2 | PASS |
| One cell zero | 1 ⏎ 1 ⏎ 0 | Top performer: Student 1 Total: 0; Low-average subject: 1 | PASS |
| One cell full marks | 1 ⏎ 1 ⏎ 100 | Average: 100.0 Highest: 100 Lowest: 100 | PASS |
| All top ties | 2 ⏎ 2 ⏎ 30 ⏎ 50 ⏎ 40 ⏎ 40 | Top performer: Student 1 Total: 80; Top performer: Student 2 Total: 80; Low-average subject: 1 | PASS |
| Exact weak threshold | 1 ⏎ 1 ⏎ 40 | Subject: 1 Total: 40 Average: 40.0 | PASS |
| Invalid counts and marks recovered | 0 ⏎ 1 ⏎ 11 ⏎ 1 ⏎ abc ⏎ -1 ⏎ 101 ⏎ 50 | Invalid input:; Student: 1 Total: 50 Average: 50.0 | PASS |
