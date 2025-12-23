print("Select your ride:")
print("1. Bike")
print("2. Car")
ride = int(input("Enter the number corresponding to your ride choice: "))
if ride == 1:
    print("Select your bike type:")
    print("a. Mountain Bike")
    print("b. Road Bike")
    bike_type = input("Enter the letter corresponding to your bike type: ")
    if bike_type == 'a':
        print("You selected Mountain Bike.")
    elif bike_type == 'b':
        print("You selected Road Bike.")
elif ride == 2:
    print("Select your car type:")
    print("a. Sedan")
    print("b. SUV")
    car_type = input("Enter the letter corresponding to your car type: ")
    if car_type == 'a':
        print("You selected Sedan.")
    elif car_type == 'b':
        print("You selected SUV.")