#keep asking for a number until the user enters 'stop'then print thee highest and lowest numbers entered
highest=0
lowest=0
count=0
while True:
    entry=input("Enter number(stop): ")
    if entry.lower()=="stop":
       break 
    value=int(entry)
    if count==0:
        highest=value
        lowest=value
    else:
        if value>highest:
            highest=value
        if value<lowest:
            lowest=value
    count=count+1
if count>0:
    print("Highest:",highest)
    print("Lowest:",lowest)
else:
    print("No numbers entered")
        
    