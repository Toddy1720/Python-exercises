#side notes
#............Learn lists, functions




#password checker
psd=input("Set password: ")
upper = lower = symbols = digits = 0

for i in psd:
    if i.isupper():
        upper += 1
    elif i.islower():
         lower +=1
    elif i.isdigit():
         digits +=1
    else:
         symbols +=1
        
missing=[]
if not upper: missing.append("uppercase")
if not lower: missing.append("lowercase")
if not digits: missing.append("digit")
if not symbols: missing.append("symbol")

if len(psd)>= 8 and not missing:
    print("strong password")
else:
    print("Weak password")
    
    
    
    
