# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid balance and count/]
B --> C[Initialise totals]
C --> D{More transactions?}
D -- Yes --> E[/Read type and amount/]
E --> F{Valid type and amount?}
F -- No --> G[/Reject and count rejection/]
F -- Yes --> H{Deposit?}
H -- Yes --> I[Add amount and count acceptance]
H -- No --> J{Within both limits and balance?}
J -- No --> G
J -- Yes --> K[Subtract amount and count acceptance]
G --> D
I --> L[/Print updated balance/]
K --> L
L --> D
D -- No --> M[/Print balance and summary totals/]
M --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
