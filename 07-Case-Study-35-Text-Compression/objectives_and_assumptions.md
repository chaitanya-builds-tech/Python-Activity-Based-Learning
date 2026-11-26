# Objectives and assumptions

## Objectives

- Detect boundaries between consecutive character runs.
- Encode each run, including the last run.
- Compare lengths honestly, including empty and non-beneficial inputs.

## Assumptions

Input is one line of text; spaces and case are preserved. Encoding is character followed by decimal run length, including runs of one. Example aaabb becomes a3b2. Empty input encodes to empty text. Counts can have multiple digits. Digit characters are accepted, but the result is a display-only run encoding and is not guaranteed to be unambiguously decodable; decoding is outside this case study. Benefit means strictly fewer Python string characters, not fewer storage bytes.

Numeric fields accept decimal whole numbers only, with at most nine characters after trimming surrounding whitespace. Signs, decimal points and scientific notation are rejected. Conditions and loops perform validation before conversion. Counts have explicit upper bounds. Input is entered interactively; ending the input stream or interrupting the process ends the run. No exception handling or file operations are used in the solution.
