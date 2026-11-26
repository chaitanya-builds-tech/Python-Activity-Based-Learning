print("TUPLE-BASED PRODUCT CATALOGUE AUDIT")
count_text = input("Number of product records: ").strip()
while not count_text.isdecimal() or len(count_text) > 9 or int(count_text) < 1 or int(count_text) > 50:
    print("Invalid input: enter a whole number from 1 to 50.")
    count_text = input("Number of product records: ").strip()
count = int(count_text)
catalogue = ()
for index in range(count):
    print("Product record", index + 1)
    product_id = input("Product ID: ").strip()
    price_text = input("Unit price (whole rupees): ").strip()
    quantity_text = input("Quantity: ").strip()
    catalogue = catalogue + ((product_id, price_text, quantity_text),)
accepted_ids = []
total_value = 0
valid_count = 0
invalid_count = 0
for index in range(len(catalogue)):
    # Unpack each immutable tuple before validating its fields.
    product_id, price_text, quantity_text = catalogue[index]
    valid = True
    print("Audit record", index + 1)
    if product_id == "":
        print("Invalid: product ID is empty.")
        valid = False
    if product_id in accepted_ids:
        print("Invalid: duplicate accepted product ID.")
        valid = False
    if not price_text.isdecimal() or len(price_text) > 9 or int(price_text) < 1 or int(price_text) > 1000000:
        print("Invalid: price must be a whole number from 1 to 1000000.")
        valid = False
    if not quantity_text.isdecimal() or len(quantity_text) > 9 or int(quantity_text) < 0 or int(quantity_text) > 1000000:
        print("Invalid: quantity must be a whole number from 0 to 1000000.")
        valid = False
    if valid:
        price = int(price_text)
        quantity = int(quantity_text)
        value = price * quantity
        total_value = total_value + value
        valid_count = valid_count + 1
        accepted_ids.append(product_id)
        print("Product:", product_id, "Inventory value:", value)
        if quantity < 5:
            print("Replenishment required:", product_id)
    else:
        invalid_count = invalid_count + 1
print("Valid records:", valid_count)
print("Invalid records:", invalid_count)
print("Total inventory value:", total_value)
