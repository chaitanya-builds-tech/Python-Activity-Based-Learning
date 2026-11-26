# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read valid count and raw product records/]
B --> C[Build catalogue using tuple concatenation]
C --> D{More tuples to audit?}
D -- Yes --> E[Unpack ID, price and quantity]
E --> F[Validate all fields and accepted ID uniqueness]
F --> G{Record valid?}
G -- No --> H[/Print field failures and count invalid record/]
G -- Yes --> I[Calculate value, add total and remember ID]
I --> J{Quantity below five?}
J -- Yes --> K[/Print value and replenishment flag/]
J -- No --> L[/Print value/]
H --> D
K --> D
L --> D
D -- No --> M[/Print valid count, invalid count and total/]
M --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
