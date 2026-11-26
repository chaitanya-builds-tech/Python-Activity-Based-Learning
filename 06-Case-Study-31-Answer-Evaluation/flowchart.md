# Flowchart

```mermaid
flowchart TD
A([Start]) --> B[/Read answer key/]
B --> C{Length and characters valid?}
C -- No --> B
C -- Yes --> D[/Read valid student count/]
D --> E{More students?}
E -- Yes --> N[/Read nonempty name/]
N --> F[/Read answers/]
F --> G{Answer length and characters valid?}
G -- No --> F
G -- Yes --> H[Compare positions and count three outcomes]
H --> I[Calculate four times correct minus incorrect]
I --> J[/Print student results/]
J --> E
E -- No --> Z([End])
```

For each numeric input, validation checks decimal text and length before conversion, then checks its range; invalid input displays a message and returns to the same prompt. Other validation and processing details are expanded in the algorithm and pseudocode.
