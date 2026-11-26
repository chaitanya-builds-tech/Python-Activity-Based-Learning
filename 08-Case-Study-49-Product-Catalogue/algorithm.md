# Algorithm

1. Start.
2. Read a valid record count; create an empty catalogue tuple.
3. Read ID, price text and quantity text for each record; form a record tuple and concatenate it to the catalogue.
4. Unpack each record. Independently check nonempty ID, duplicate of an accepted ID, price format/range and quantity format/range. Print every failed field condition.
5. Skip invalid records. For a valid record, convert price and quantity to integers, calculate their product, add it to total inventory value and remember the accepted ID.
6. Print each valid product value and flag quantities below five; finish with valid count, invalid count and total value.
7. End.
