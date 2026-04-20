units = int(input("Enter nuber of units you consumed: "))

if(units < 50):
    amount = units * 2.60
    surcharge =25

elif (units < 100):
    amount = 130 + ((units - 100 )*3.25)
    surcharge = 35

elif (units <= 200):
    amount = 130 + 165.20 + ((units-200)* 5.26)
    surcharge = 45

else:
    amount = 130 + 165.20 + 526 + ((units-200)*8.45)
    surcharge = 75

total = amount + surcharge
print("\n The Elecetricity bill is =  %.2f" %total)