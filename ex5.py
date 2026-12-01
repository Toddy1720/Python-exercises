#Slicing off a string until it's an empty string
word=input("Enter word: ")

while word:
    print(word,end=" ")
    word=word[1:]