age=int(input("Enter your age: "))

while age>120 or age<=0:
    print("Invalid age!!")
    age=int(input("Enter your age: "))
else:
    print(f"Your age is {age}")
