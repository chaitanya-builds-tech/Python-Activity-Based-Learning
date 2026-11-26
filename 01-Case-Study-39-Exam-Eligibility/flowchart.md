# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read and validate four inputs/]
B --> C[Set unmet count to zero]
C --> D{Attendance below 75?}
D -- Yes --> E[/Report attendance; increment count/]
D -- No --> F{Labs below 10?}
E --> F
F -- Yes --> G[/Report labs; increment count/]
F -- No --> H{Marks below 20?}
G --> H
H -- Yes --> I[/Report marks; increment count/]
H -- No --> J{Fees above zero?}
I --> J
J -- Yes --> K[/Report fees; increment count/]
J -- No --> L{Count equals zero?}
K --> L
L -- Yes --> M[/Print Eligible/]
L -- No --> N[/Print count and Not eligible/]
M --> Z([End])
N --> Z
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
