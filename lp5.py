#password strength checker:Ask for a password, loop through each character and count lowercase, uppercase, digits and symbols
#A password is strong if it has 8 or more characters and has all the above threshold
pw=input("Set password: ")
upper = lower = digits = symbols = 0 #4 variables starting at 0 used to count each element in the password

for ch in pw: #checks one character at a time
    if ch.isupper():
        upper +=1
    elif ch.islower():
        lower +=1
    elif ch.isdigit():
        digits +=1
    else:
        symbols +=1
        
missing = []  #empty list that acts as a list of problems, it get's updated everytime a problem is found
if not upper: missing.append("uppercase")
if not lower: missing.append("lowercase")
if not digits: missing.append("digit")
if not symbols: missing.append("symbol")

if len(pw) >= 8 and not missing: #confirms none of the problems was found in the password, checks if password => 8
    print("Strong password")
else:
    print("Weak password, Missing:", missing, "| length ok:", len(pw) >= 8)

      