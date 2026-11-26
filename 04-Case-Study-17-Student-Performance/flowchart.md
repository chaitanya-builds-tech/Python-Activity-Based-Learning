# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid student count/]
B --> C{More students?}
C -- Yes --> D[/Read nonempty name and paired subject marks/]
D --> T[Set subject position and totals to zero]
T --> U{More subjects?}
U -- Yes --> E[Calculate current minus previous score]
E --> F[/Print improvement, decline or no change/]
F --> V{Current score below 40?}
V -- Yes --> Y[/Print latest weak subject/]
V -- No --> W{Both exam scores below 40?}
Y --> W
W -- Yes --> X[/Flag consistently weak subject/]
W -- No --> P[Accumulate totals and advance subject]
X --> P
P --> U
U -- No --> G[Calculate averages and average change]
G --> H{Change at least 5?}
H -- Yes --> I[/Print Improving/]
H -- No --> J{Change at most minus 5?}
J -- Yes --> K[/Print Declining/]
J -- No --> L[/Print Stable/]
I --> C
K --> C
L --> C
C -- No --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.

The weak-subject checks are applied separately to each subject before calculating the averages. Both previous and current marks must be below 40 for consistent weakness.
