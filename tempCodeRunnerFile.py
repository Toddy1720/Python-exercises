#Ask for a number,print them until the user enters 0, print the sum of all numbers entered
p=int(input("Enter number: "))
sum=0
while p !=0:
    p=int(input("Enter number: "))
    sum=sum+p
else:
    print(f"the total is {sum}")
