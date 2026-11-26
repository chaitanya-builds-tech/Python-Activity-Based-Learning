# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read password/]
B --> C[Initialise flags and run length]
C --> D{More characters?}
D -- Yes --> E[Update category flags and consecutive run]
E --> D
D -- No --> F[Check length, categories, repetition and whitespace]
F --> G[/Report every failure/]
G --> H[Check each prohibited substring and report matches]
H --> I{Zero failures?}
I -- Yes --> J[/Print Valid/]
I -- No --> K[/Print failure count and Invalid/]
J --> Z([End])
K --> Z
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
