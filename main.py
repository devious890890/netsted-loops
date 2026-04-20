medical_attendace = input("Did you have a medical cause? (Y/N)").strip().upper()

if medical_attendace == "Y":
    print("You are allowed")

else:
    attendance = input("Enter your attendace here: ")
    if attendance>= 75:
        print("You are allowed")   
    else:
        print("You are not allowed")