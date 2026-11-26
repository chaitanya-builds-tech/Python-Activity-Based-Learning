# Executed test cases

Input cells show lines in the exact entry order; `⏎` means press Enter and `(empty)` means an empty line. Each scenario was executed independently.

| Test | Input lines | Expected output checks | Result |
| --- | --- | --- | --- |
| Multiple days | 3 ⏎ 100 ⏎ 90 ⏎ 80 ⏎ 60 ⏎ 0 ⏎ 0 | Total leftover: 30; Overall waste percentage: 16.666666666666668; Days above 10%: 1 | PASS |
| Exact ten percent | 1 ⏎ 100 ⏎ 90 | Waste percentage: 10.0; Days above 10%: 0 | PASS |
| No preparation | 1 ⏎ 0 ⏎ 0 | Overall waste percentage: 0.0; Days above 10%: 0 | PASS |
| All wasted | 1 ⏎ 50 ⏎ 0 | Waste percentage: 100.0; Days above 10%: 1 | PASS |
| Invalid inputs recovered | 0 ⏎ 1 ⏎ abc ⏎ -1 ⏎ 10 ⏎ 11 ⏎ -2 ⏎ 10 | Invalid input:; Total leftover: 0 | PASS |
| Weighted total differs from daily mean | 2 ⏎ 100 ⏎ 100 ⏎ 10 ⏎ 0 | Overall waste percentage: 9.090909090909092; Days above 10%: 1 | PASS |
