print("EXAMINATION ELIGIBILITY")
attendance_text = input("Attendance percentage: ").strip()
while not attendance_text.isdecimal() or len(attendance_text) > 9 or int(attendance_text) < 0 or int(attendance_text) > 100:
    print("Invalid input: enter a whole number from 0 to 100.")
    attendance_text = input("Attendance percentage: ").strip()
attendance = int(attendance_text)
labs_text = input("Completed laboratories (out of 10): ").strip()
while not labs_text.isdecimal() or len(labs_text) > 9 or int(labs_text) < 0 or int(labs_text) > 10:
    print("Invalid input: enter a whole number from 0 to 10.")
    labs_text = input("Completed laboratories (out of 10): ").strip()
labs = int(labs_text)
internal_text = input("Internal marks (out of 40): ").strip()
while not internal_text.isdecimal() or len(internal_text) > 9 or int(internal_text) < 0 or int(internal_text) > 40:
    print("Invalid input: enter a whole number from 0 to 40.")
    internal_text = input("Internal marks (out of 40): ").strip()
internal = int(internal_text)
fees_text = input("Outstanding fees (rupees): ").strip()
while not fees_text.isdecimal() or len(fees_text) > 9 or int(fees_text) < 0 or int(fees_text) > 1000000:
    print("Invalid input: enter a whole number from 0 to 1000000.")
    fees_text = input("Outstanding fees (rupees): ").strip()
fees = int(fees_text)

# Check every condition independently so every reason is reported.
unmet = 0
if attendance < 75:
    print("Unmet: attendance must be at least 75%.")
    unmet = unmet + 1
if labs < 10:
    print("Unmet: all 10 laboratories must be complete.")
    unmet = unmet + 1
if internal < 20:
    print("Unmet: internal marks must be at least 20/40.")
    unmet = unmet + 1
if fees > 0:
    print("Unmet: outstanding fees must be cleared.")
    unmet = unmet + 1
if unmet == 0:
    print("Final status: Eligible")
else:
    print("Unmet requirements:", unmet)
    print("Final status: Not eligible")
