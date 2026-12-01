#Savings goal: ask for a savings target and a monthly deposit,each month add the deposit, then add 1% interest on the whole balance, print how many months it takes to reach the goal
target=int(input("What's your target: "))
amount=0
months=0
while amount < target:
    deposit=int(input("Enter your deposit: "))
    amount=(amount+deposit)*1.01
    print(f"The total amount is {amount}")
    months=months+1  
print(f"You hit your target, it took you {months} months")
print(f"The total amount is {amount}")