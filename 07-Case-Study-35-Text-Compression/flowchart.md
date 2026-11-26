# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read text/]
B --> C[Set encoded text empty]
C --> D{Text nonempty?}
D -- No --> K[/Print encoding and lengths/]
D -- Yes --> E[Set first character and count one]
E --> F{More characters?}
F -- Yes --> G{Same as current character?}
G -- Yes --> H[Increase count]
G -- No --> I[Append completed run and start next run]
H --> F
I --> F
F -- No --> J[Append final run]
J --> K
K --> L{Encoding shorter?}
L -- Yes --> M[/Print benefit and saving/]
L -- No --> N[/Print not beneficial/]
M --> Z([End])
N --> Z
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
