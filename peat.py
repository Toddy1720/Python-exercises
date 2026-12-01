import random
first,last=input("What's your name? ").split()
no=input("Enter no. ")
eno=(random.sample(no,2))
pa="".join(eno)
mail=(first+last+pa+"@gmail.com").lower()

print(mail)
