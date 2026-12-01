#FOR LOOPS EXERCISES: How to work out conditionals to break problems in python
#a for loop program that takes the first name and prints it by ommiting the first character until it remains with one charactecr
first, last=input("Enter name: ").split()
for i in first:
    print(first)
    first=first[1:]
