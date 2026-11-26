# Algorithm

1. Start.
2. Read a valid student count and define the three subject names.
3. For each student, read a nonempty name, then valid previous and current marks for each subject and store them in two lists.
4. For each subject calculate current minus previous score; print Improvement, Decline or No change. Flag a current score below 40 as weak. Flag a subject as consistently weak only when both previous and current marks are below 40.
5. Accumulate previous and current totals; divide each by three to calculate averages and their difference.
6. Classify average change using +5 and -5 boundaries; print both averages, the change and classification. Repeat for the remaining students.
7. End.
