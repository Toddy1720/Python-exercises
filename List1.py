#
L = []
#appending items in an empty list
L.append("mango")
L.append("orange")
L.append("apple")
print(L)

L.insert(0, "cherry") #adding an item at the beginning of a list
print(L)

L.remove("apple")  #remove an item from a list
print(L)

#Loop and print: Given a list of numbers, print each one on its own line, then print each number doubled.
S = [2, 45, 6, 78]
for i in S:
    print(i,":", i*2)
    

#sum and average >> without using sum(), loop through a list of numbers to find the total and the average.
H = [56, 88, 100, 67, 78]
A = 0
S = 0
r = 0
for i in H:
    r += i
    A = r//(len(H))
    S += i
print(f"Sum:{S} Average:{A}")    
    

#min and max: find the largest and smallest numbers in a list without max(), min()
largest = H[0]
smallest = H[0]
for i in H:
    if i>largest:
        largest = i
    if i<smallest:
        smallest = i
print(f"largest:{largest} smallest:{smallest}")

#filter evens: from a list of 1-20, build a new list containing only the even numbers
L1 = list(range(1,21))
L2 = []

for i in L1:
    if i%2 == 0:
        L2.append(i) #keeps adding even number items to the empty list L2
print(L2)

#Slicing: given a list of 10 items, print the first 3, the second 3, reversed list, every second item
List1 = list(range(1,11))
p = (List1[:3])
r = (List1[-3:])
print(p[1], r[1])

print(List1[::-1]) #reversing a list

#To-do app: Build a menu loop where the user can add a task, remove a task, view all tasks or quit
tasks = []
while True:
    choice = input("add/remove/view/quit: ").lower()
    if choice == "add":
        task = input("Add task: ")
        tasks.append(task)
    
    elif choice == "remove":
        task = input("Remove task: ")
        if task in tasks:
            tasks.remove(task)
        else:
            print("Task not found")
    elif choice == "view":
        print(f"Your lists:{tasks}")
    elif choice == "quit":
        break
    else:
        print("Invalid choice")
        
        
    
    


        
    

    
   
    
