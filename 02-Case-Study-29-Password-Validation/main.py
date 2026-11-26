print("PASSWORD POLICY VALIDATION")
password = input("Password to evaluate: ")
upper = False
lower = False
digit = False
special = False
whitespace = False
repeated = False
previous = ""
run = 0
for character in password:
    if character in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        upper = True
    if character in "abcdefghijklmnopqrstuvwxyz":
        lower = True
    if character in "0123456789":
        digit = True
    if character in "!@#$%^&*":
        special = True
    if character.isspace():
        whitespace = True
    if character == previous:
        run = run + 1
    else:
        run = 1
    if run >= 3:
        repeated = True
    previous = character
failures = 0
if len(password) < 8:
    print("Failed: minimum length is 8.")
    failures = failures + 1
if not upper:
    print("Failed: uppercase letter required.")
    failures = failures + 1
if not lower:
    print("Failed: lowercase letter required.")
    failures = failures + 1
if not digit:
    print("Failed: digit required.")
    failures = failures + 1
if not special:
    print("Failed: symbol from !@#$%^&* required.")
    failures = failures + 1
if repeated:
    print("Failed: three identical consecutive characters.")
    failures = failures + 1
if whitespace:
    print("Failed: whitespace is not allowed.")
    failures = failures + 1
for prohibited in ("password", "admin", "1234"):
    if prohibited in password.lower():
        print("Failed: prohibited substring:", prohibited)
        failures = failures + 1
if failures == 0:
    print("Password status: Valid")
else:
    print("Failed conditions:", failures)
    print("Password status: Invalid")
