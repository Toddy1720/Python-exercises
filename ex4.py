#A program that let's you print numbers from startingb point to the limit in one line
a=int(input("Enter your starting point no: "))
b=int(input("Enter your limit: "))

while a != 0:
    if a<=b:
      print(a,end="")
      a+=1

