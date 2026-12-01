#A python file that asks your age. shouldn"t accept age below 0 or age above 120, prints entered age with your name
name=input("Enter your name: ")
age=int(input("Enter your age:"))

while age>=120 or age <0:
    print("Invalid age")
    age=int(input("Enter your age: "))
    
else:
    print(f"Your name is {name}, you're {age} years old")