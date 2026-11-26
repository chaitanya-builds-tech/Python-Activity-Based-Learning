# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Mixed outcomes | ABCD ⏎ 1 ⏎ Jaswanth ⏎ AB-D | Correct: 3; Incorrect: 0; Unanswered: 1; Score: 12 | PASS |
| One-question boundary | A ⏎ 1 ⏎ A ⏎ a | Correct: 1; Score: 4 | PASS |
| All wrong negative score | ABCD ⏎ 1 ⏎ B ⏎ BCDA | Incorrect: 4; Score: -4 | PASS |
| All unanswered | ABCD ⏎ 1 ⏎ C ⏎ ---- | Unanswered: 4; Score: 0 | PASS |
| Invalid key, name and answers recovered | (empty) ⏎ AX ⏎ AB ⏎ 0 ⏎ 1 ⏎ (empty) ⏎ D ⏎ A ⏎ AE ⏎ AB | Invalid key:; name cannot be empty; Invalid answers:; Score: 8 | PASS |
| Two students | AB ⏎ 2 ⏎ A ⏎ AB ⏎ B ⏎ B- | Student: A; Student: B; Score: -1 | PASS |
