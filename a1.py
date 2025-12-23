
Value = str(input("Do you have a medical cause? (yes/no): "))

if Value == "yes":
  print("You can attend the exam")
else:
  attendance = str(input("Do you have at least 75% attendance? (yes/no): "))
if attendance == "yes":
  print("You can attend the exam")
else:
  print("You cannot attend the exam")
