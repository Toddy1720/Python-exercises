#Login system: store users in a dictionary . give 3 attempts to enter a valid username and password.
#print "Welcome!" on success, or "Account locked" if all 3 fail

systm={"sam":"west254", "Gene":"32ty", "alex":"set44"}
wrong=0



for attempt in range(3):   #Sets a 3 password attempt limit within for loop
    user=input("username: ")  #Uses systm key as username
    psd=input("Enter password: ")  #uses value key as password
    if systm.get(user) == psd:  #since dictionaries use keys to hold values, we make a reference for the key(username), to match with value(password)
        print(f"Welcome {user}!") #A welcome message if there's a match
        break
    
    print(f"Wrong, {2-attempt} trys left!")
    
else:
    print("Wrong! Account locked!")
    
        
#>> we use function get() in a dictionary to extract values from a dictioonary without crushing
    #::basic syntax>> dictionary.get(key,value)
