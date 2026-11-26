# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid count and records into lists/]
B --> C[Initialise suspicious list and position]
C --> D{More positions?}
D -- Yes --> E[Search earlier IDs and construct reasons]
E --> F{Amount exceeds 50000?}
F -- Yes --> G[Append amount reason]
F -- No --> H{Any reasons?}
G --> H
H -- Yes --> I[Append suspicious nested record]
H -- No --> J[Advance position]
I --> J
J --> D
D -- No --> K[/Print suspicious records and count/]
K --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
