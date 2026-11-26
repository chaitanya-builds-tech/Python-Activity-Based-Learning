print("ATM TRANSACTION SEQUENCE")
balance_text = input("Initial balance (rupees): ").strip()
while not balance_text.isdecimal() or len(balance_text) > 9 or int(balance_text) < 0 or int(balance_text) > 1000000:
    print("Invalid input: enter a whole number from 0 to 1000000.")
    balance_text = input("Initial balance (rupees): ").strip()
balance = int(balance_text)
count_text = input("Number of transactions: ").strip()
while not count_text.isdecimal() or len(count_text) > 9 or int(count_text) < 1 or int(count_text) > 50:
    print("Invalid input: enter a whole number from 1 to 50.")
    count_text = input("Number of transactions: ").strip()
count = int(count_text)
deposited = 0
withdrawn = 0
accepted = 0
rejected = 0
for index in range(count):
    print("Transaction", index + 1)
    kind = input("Type (D deposit / W withdraw): ").strip().upper()
    amount_text = input("Amount (whole rupees): ").strip()
    if kind != "D" and kind != "W":
        print("Rejected: unknown transaction type.")
        rejected = rejected + 1
    elif not amount_text.isdecimal() or len(amount_text) > 9 or int(amount_text) < 1 or int(amount_text) > 1000000:
        print("Rejected: amount must be a whole number from 1 to 1000000.")
        rejected = rejected + 1
    else:
        amount = int(amount_text)
        if kind == "D":
            balance = balance + amount
            deposited = deposited + amount
            accepted = accepted + 1
            print("Deposit accepted. Balance:", balance)
        elif amount > 10000:
            print("Rejected: per-withdrawal limit is 10000.")
            rejected = rejected + 1
        elif withdrawn + amount > 20000:
            print("Rejected: daily withdrawal limit is 20000.")
            rejected = rejected + 1
        elif amount > balance:
            print("Rejected: insufficient balance.")
            rejected = rejected + 1
        else:
            balance = balance - amount
            withdrawn = withdrawn + amount
            accepted = accepted + 1
            print("Withdrawal accepted. Balance:", balance)
print("Final balance:", balance)
print("Total deposited:", deposited)
print("Total withdrawn:", withdrawn)
print("Accepted transactions:", accepted)
print("Rejected transactions:", rejected)
