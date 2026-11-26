# Algorithm

1. Start.
2. Read the text without removing whitespace and initialise encoded text to empty.
3. If text is not empty, take the first character and set its count to one.
4. Visit remaining characters. Increase the count when equal to the current character; otherwise append the completed character and count, then start a new run.
5. Append the final run after the loop; empty text skips all run processing.
6. Print encoded text, original length and encoded length. If encoded length is smaller, print the saving; otherwise print that compression is not beneficial.
7. End.
