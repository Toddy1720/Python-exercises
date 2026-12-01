#extract two initials from your name. the first letters of two name in capital and the first three letters and the last 2 letters of both names
name=input("Enter your name: ")
n1,n2=name.split(" ")

initial1=((n1[0]+n2[0]).upper())
initial2=(n1[:3]+n2[-2:])

print(f"{initial1},{initial2}")

#Random pin from a word:ask a word with at lleast four letters, pick 3 letters randomly from it to create a 3 letter pin
import random
word=input("Enter the word: ")
if len(word)>=4:
    I1=random.randint(0,len(word)-1)
    L1=(word[I1])

    I2=random.randint(0,len(word)-2)
    L2=(word[I2])

    I3=random.randint(0,len(word)-3)
    L3=(word[I3])

    print((L1+L2+L3).upper())
else:
    print("Your word is too short")

