# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Improvement | 1 ⏎ Jaswanth ⏎ 60 ⏎ 70 ⏎ 50 ⏎ 55 ⏎ 70 ⏎ 75 | Average change: 6.666666666666667; Classification: Improving | PASS |
| Positive boundary | 1 ⏎ A ⏎ 40 ⏎ 45 ⏎ 40 ⏎ 45 ⏎ 40 ⏎ 45 | Average change: 5.0; Classification: Improving | PASS |
| Negative boundary and weakness | 1 ⏎ B ⏎ 44 ⏎ 39 ⏎ 44 ⏎ 39 ⏎ 44 ⏎ 39 | Weak subject: Python; Average change: -5.0; Classification: Declining | PASS |
| Stable and weak boundary | 1 ⏎ C ⏎ 40 ⏎ 40 ⏎ 40 ⏎ 40 ⏎ 40 ⏎ 40 | Python No change; Classification: Stable | PASS |
| Invalid inputs recovered | 0 ⏎ 1 ⏎ (empty) ⏎ D ⏎ -1 ⏎ 101 ⏎ 40 ⏎ abc ⏎ 40 ⏎ 40 ⏎ 40 ⏎ 40 ⏎ 40 | name cannot be empty; Invalid input:; Classification: Stable | PASS |
| Two students | 2 ⏎ A ⏎ 0 ⏎ 0 ⏎ 0 ⏎ 0 ⏎ 0 ⏎ 0 ⏎ B ⏎ 100 ⏎ 90 ⏎ 100 ⏎ 90 ⏎ 100 ⏎ 90 | Student: A; Student: B; Classification: Declining | PASS |
| Consistently weak across both exams | 1 ? Review ? 30 ? 35 ? 70 ? 75 ? 80 ? 85 | Weak subject: Python; Consistently weak subject: Python | PASS |
| Weak only in latest exam | 1 ? Review ? 80 ? 35 ? 70 ? 75 ? 80 ? 85 | Weak subject: Python; ABSENT: Consistently weak subject: | PASS |
| Recovered from earlier weakness | 1 ? Review ? 35 ? 45 ? 70 ? 75 ? 80 ? 85 | Python Improvement: 10; ABSENT: Weak subject:; ABSENT: Consistently weak subject: | PASS |
| Consistency threshold exactly forty | 1 ? Review ? 40 ? 39 ? 70 ? 75 ? 80 ? 85 | Weak subject: Python; ABSENT: Consistently weak subject: | PASS |
