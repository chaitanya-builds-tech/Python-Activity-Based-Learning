print("TEXT COMPRESSION USING CHARACTER RUNS")
text = input("Text: ")
encoded = ""
if len(text) > 0:
    current = text[0]
    count = 1
    for index in range(1, len(text)):
        if text[index] == current:
            count = count + 1
        else:
            encoded = encoded + current + str(count)
            current = text[index]
            count = 1
    # The final run has no following character to trigger its output.
    encoded = encoded + current + str(count)
print("Encoded text:", encoded)
print("Original length:", len(text))
print("Encoded length:", len(encoded))
if len(encoded) < len(text):
    print("Compression is beneficial.")
    print("Characters saved:", len(text) - len(encoded))
else:
    print("Compression is not beneficial.")
