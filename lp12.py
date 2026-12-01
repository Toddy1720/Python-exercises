import string   #imports in-built sting modules like punctuatios
sen=input("Write your sentense: ")
for i in string.punctuation:
    sen = sen.replace(i, '')
print(sen)
