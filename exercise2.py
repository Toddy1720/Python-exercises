word=input("Enter word: ")
letter=input("Enter letter: ")
count=0

for char in word:
    if char==letter:
        count=count+1
print(count)        


#Scramble a word
import random
pat=input("Enter word: ").upper()

r=random.sample(pat,len(pat))
new="".join(r)

print(new)



