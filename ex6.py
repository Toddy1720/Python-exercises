#ask for a positive whole number, reverse it using maths only(no text), and say whether it is a palindrome number
# ie 12321 gives reversed 12321 and palindrome

n=int(input("Enter number; "))
original=n
reversed=0
while n>0:
    dig=n % 10
    reversed=reversed*10 + dig
    n=n//10
print(f"Reversed:{reversed}")
if reversed==original:
    print("palindrome")
else:
    print("Not a palindrome")