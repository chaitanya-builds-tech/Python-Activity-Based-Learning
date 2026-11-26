# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Beneficial runs | aaaabbbcc | Encoded text: a4b3c2; Characters saved: 3 | PASS |
| Single character | a | Encoded text: a1; Encoded length: 2; Compression is not beneficial. | PASS |
| Equal lengths | aabb | Encoded text: a2b2; Original length: 4; Encoded length: 4; Compression is not beneficial. | PASS |
| Empty input | (empty) | Original length: 0; Encoded length: 0; Compression is not beneficial. | PASS |
| Multi-digit run | aaaaaaaaaaaa | Encoded text: a12; Characters saved: 9 | PASS |
| Whitespace and digit preserved | 11   | Encoded text: 12 2; Original length: 4 | PASS |
| Case-sensitive runs | AaA | Encoded text: A1a1A1 | PASS |
