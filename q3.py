#menu loop
a=1
b=2
c=3

d=int(input("choose(1.Hello, 2.Add two numbers, 3.Quit): "))
while d !=3:
    if d==a:
        print("Hello")
        d=int(input("choose(1.Hello, 2.Add two numbers, 3.Quit): "))
    elif d==b:
        print("Add two numbers")
        d=int(input("choose(1.Hello, 2.Add two numbers, 3.Quit): "))
    elif d==c:
        print("Quit")
        break


