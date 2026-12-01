#keep asking for a number until the user enters 'stop'then print thee highest and lowest numbers entered
a=input("Enter number: ")
while a !="stop":
    a=input("Enter number: ")
    print(int(a))
print(max(int(a),min(int(a))))    