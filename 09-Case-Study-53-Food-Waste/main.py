print("FOOD WASTE MONITORING")
days_text = input("Number of days: ").strip()
while not days_text.isdecimal() or len(days_text) > 9 or int(days_text) < 1 or int(days_text) > 31:
    print("Invalid input: enter a whole number from 1 to 31.")
    days_text = input("Number of days: ").strip()
days = int(days_text)
prepared_meals = []
served_meals = []
for day in range(days):
    print("Day", day + 1)
    prepared_text = input("Meals prepared: ").strip()
    while not prepared_text.isdecimal() or len(prepared_text) > 9 or int(prepared_text) < 0 or int(prepared_text) > 100000:
        print("Invalid input: enter a whole number from 0 to 100000.")
        prepared_text = input("Meals prepared: ").strip()
    prepared = int(prepared_text)
    served_text = input("Meals served: ").strip()
    while not served_text.isdecimal() or len(served_text) > 9 or int(served_text) < 0 or int(served_text) > prepared:
        print("Invalid input: served meals must be from 0 to", prepared)
        served_text = input("Meals served: ").strip()
    served = int(served_text)
    prepared_meals.append(prepared)
    served_meals.append(served)
total_prepared = 0
total_leftover = 0
excessive_days = 0
for day in range(days):
    leftover = prepared_meals[day] - served_meals[day]
    if prepared_meals[day] == 0:
        percentage = 0.0
    else:
        percentage = leftover * 100 / prepared_meals[day]
    print("Day:", day + 1, "Leftover:", leftover, "Waste percentage:", percentage)
    if percentage > 10:
        print("Excessive waste: Day", day + 1)
        excessive_days = excessive_days + 1
    total_prepared = total_prepared + prepared_meals[day]
    total_leftover = total_leftover + leftover
if total_prepared == 0:
    overall_percentage = 0.0
else:
    overall_percentage = total_leftover * 100 / total_prepared
print("Total prepared:", total_prepared)
print("Total leftover:", total_leftover)
print("Overall waste percentage:", overall_percentage)
print("Days above 10%:", excessive_days)
