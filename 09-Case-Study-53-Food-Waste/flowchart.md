# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid day count and daily prepared and served lists/]
B --> C[Initialise totals and day position]
C --> D{More days?}
D -- Yes --> E[Calculate leftover]
E --> F{Prepared equals zero?}
F -- Yes --> G[Set daily percentage zero]
F -- No --> H[Calculate daily percentage]
G --> I[/Print daily results/]
H --> I
I --> J{Percentage above ten?}
J -- Yes --> K[/Flag day and increase excessive count/]
J -- No --> L[Accumulate totals and advance day]
K --> L
L --> D
D -- No --> M[Calculate overall percentage with zero-total guard]
M --> N[/Print totals and excessive-day count/]
N --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
