# Algorithm

1. Start.
2. Read the password exactly as entered; do not strip whitespace.
3. Initialise category flags, whitespace and repetition flags, previous character and run length.
4. Visit each character. Update category and whitespace flags; reset or increase the consecutive run length and flag any run of three or more.
5. Check minimum length and each category independently, printing every failed condition.
6. Check repetition, whitespace, and each prohibited substring in the lowercase password; report every failure.
7. Print Valid only if the failure count is zero; otherwise print the count and Invalid.
8. End.
