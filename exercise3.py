#ask for a number and count the number of digits it has
n=int(input("Enter number: "))
t=0
while n>0:
    n=n//10
    t=t+10
print(f"Your number has {t} digits")    
    
