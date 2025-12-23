e_consum = int(input("Enter Your Electricity consumption in integers: "))
tax = 0
bill = 0
if e_consum < 50:
    bill = e_consum * 2.60
    tax = 25
if  e_consum > 50 and e_consum < 100:
    bill = e_consum * 3.25
    tax = 35
if e_consum > 100 and e_consum < 200:
    bill = e_consum * 5.26
    tax = 45
if e_consum > 200:
    bill = e_consum * 8.45
    tax = 75

total_bill = bill + tax
print("Your total electricity bill is:", total_bill)
print("Your electricity tax is:", tax)
