#>>>DICTIONARIES>> unordered collection of items
#Items are fetched by keys rather than indexes
#Operations in dictionaries
D = {}  #empty dictionary
S = {"son":44, "kyle": 67, "mash": 45, "june": 35}
#accessing values in a list
K = S["son"]  #>> we use key to access value
print(K)

#deleting dictionary key
del S["mash"]
print(S)

#Viewing dictionary keys
M = S.keys()
print(M)

#creating a list from dictionary keys
I = {"one": 1, "two": 3, "three": 3, "four": 4}
L = list(I.keys())
print(L)

# >>>> Basic dictionary operations

#changing dictionaries in place >> mutable, you can change, shrink, expand without creating a new dictionary>> just assign value to a key
#changing a value in a dictionary
I["two"] = [["step", "talk"], ["run", "sit"]] #>> A nested list in a dictionary
print(I)

#Deleting an entry in a list
del I["two"]
print(I)  #deletes the value(nested list) assigned in "two"

#add new entry to a dictionary
I["five"] = 5
print(I)

#List $ dictinary differece: list>> uses tools like slicing and append to add new items, dictionaries>> just introduce a new key with assigned value
L.append("forty") #using append to add a new item in a list
print(L)


#More dictionary methods
#key value items in a dictionary
r = list(I.values())
print(r)

print(I.items()) #returns (key, value) items in tuples inside a list for display
#There's NO left to right arrangement in dictionaries, items come randomly
#merging two dictionaaries using update() function
D = {"six": 6, "seven": 7, "eight": 8}
D2 = {"nine": 9, "ten": 10}
D.update(D2) #combines items in D with those in D2
print(D)

#pop >> deletes item from a dictionary
D.pop("ten")
print(D)






