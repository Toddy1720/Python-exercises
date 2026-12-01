#Lopp through it: given a dictionary of  students and their scores, print each as (student: marks) using 'for loop' and items()
students = {"ann":78, "pete":65, "wayne":98, "vin":77, "87":45}

for key,value in students.items():
    print(f"{key}: {value}")

#Safe lookup: ask the user for a name and look it up in a phone book dictionary. print "Not found" if it's missing, with

phone = {"ann":3456, "seth":674493, "weegner":4522, "ruth":3243, "faith":7893}   

while True:
    name =input("search name(or 'quit'): ").lower() 
    if name == "quit":
        break
        
    if name in phone:
        print(f"{name}: {phone[name]}")
    else:
        print("Not found!")
          
    
    
        
    
    