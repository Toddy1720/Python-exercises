#Ask for a word aand a number, print random letters equal to the number
import random
word=input("Enter word: ")
no=int(input("Enter number: "))

initial="".join(random.sample(word,no))
print(initial.upper())

#Email maker:ask for firdt and last name & phone no. make an email from them ie(t.odhiambo67@gmail.com)
first,last=input("What's your name?(2 names): ").split()
phone=input("Enter phone no.: ")
p=(random.sample(phone,2))
n="".join(p)

mail="".join((first[0]+"."+last+n+"@gmail.com"))

print(mail.lower())