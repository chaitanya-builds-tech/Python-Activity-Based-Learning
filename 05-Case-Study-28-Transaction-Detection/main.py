print("REPEATED TRANSACTION DETECTION")
count_text = input("Number of transactions: ").strip()
while not count_text.isdecimal() or len(count_text) > 9 or int(count_text) < 1 or int(count_text) > 50:
    print("Invalid input: enter a whole number from 1 to 50.")
    count_text = input("Number of transactions: ").strip()
count = int(count_text)
transaction_ids = []
amounts = []
for index in range(count):
    print("Record", index + 1)
    transaction_id = input("Transaction ID: ").strip()
    while transaction_id == "":
        print("Invalid input: ID cannot be empty.")
        transaction_id = input("Transaction ID: ").strip()
    amount_text = input("Amount (rupees): ").strip()
    while not amount_text.isdecimal() or len(amount_text) > 9 or int(amount_text) < 1 or int(amount_text) > 1000000:
        print("Invalid input: enter a whole number from 1 to 1000000.")
        amount_text = input("Amount (rupees): ").strip()
    amount = int(amount_text)
    transaction_ids.append(transaction_id)
    amounts.append(amount)
suspicious = []
for index in range(count):
    duplicate = False
    for earlier in range(index):
        if transaction_ids[index] == transaction_ids[earlier]:
            duplicate = True
    reasons = ""
    if duplicate:
        reasons = "Repeated ID. "
    if amounts[index] > 50000:
        reasons = reasons + "Amount exceeds 50000."
    if reasons != "":
        suspicious.append([index + 1, transaction_ids[index], amounts[index], reasons.strip()])
print("Suspicious transaction records:")
for record in suspicious:
    print("Record:", record[0], "ID:", record[1], "Amount:", record[2], "Reasons:", record[3])
print("Suspicious count:", len(suspicious))
