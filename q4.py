#Age validator:Ask for an age between 1-120,200 prints invalid age and continues to ask
A=int(input("Enter age(!-120): "))

while A<=120:
    print("Age saved")
    if A>120:
    A=int(input("Enter age(!-120): "))
        print("invalid age"),
    
    