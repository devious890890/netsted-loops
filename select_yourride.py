print("Select your ride: ")
print("1.Bike")
print("2. Car")

choice = int(input("Choose your choice here: "))

if choice == 1:
    print("Excellent, would you either like a")
    print("1.Scooty")
    print("2. Scotter")

choice2 = int(input("Enter the tye of bike here: "))

if choice2 == 1:
    print("Excellent, your scooty ride is on the way")
else:
    print("Excellent, Your scooter is on the way")

if choice == 2:
    print("What car would you like")
    print("1. Sedan")
    print("2. SUV")

choice3 = int(input("Select the type of car here: "))

if choice3 == 1:
    print("Excellent, Your sedan is coming to your location")
else:
    print("Excellent Your SUV is on the way")