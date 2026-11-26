# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid dimensions and marks/]
B --> C[Build matrix with a fresh row per student]
C --> D[Calculate row totals, averages and extremes]
D --> E[/Print row statistics/]
E --> F[Find largest row total]
F --> G[/Print all students tied at largest total/]
G --> H{More subject columns?}
H -- Yes --> I[Calculate column total, average and extremes]
I --> J[/Print column statistics/]
J --> K{Average below forty?}
K -- Yes --> L[/Flag low-average subject/]
K -- No --> M[Advance subject]
L --> M
M --> H
H -- No --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
