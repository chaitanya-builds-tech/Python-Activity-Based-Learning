# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Normal valid | Study9!xQ | Password status: Valid | PASS |
| Eight-character boundary | Abcd9!xy | Password status: Valid | PASS |
| Empty password | (empty) | Failed conditions: 5; Password status: Invalid | PASS |
| Repetition and prohibited substrings | AAAadmin1234! | three identical; prohibited substring: admin; prohibited substring: 1234; Failed conditions: 3 | PASS |
| Missing categories | abcdefgh | Failed conditions: 3 | PASS |
| Whitespace rejected | Abcd9! x | whitespace is not allowed; Password status: Invalid | PASS |
