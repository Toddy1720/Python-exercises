#sequence operations in lists
#>>support all sequence operations
L=['one', 'two', 'three']
print(len(L))  #>> Unlike stings, lists takes each member within it as an index ie
for i in L:
    print(i, end=' ')
    print(len(i), end=' ')
    break

#slicing part of a list returns a new list
print(L[1:])
#indexing in a string, always starts with 	List[0]
print(L[0]) #prints member placed at index 0 which is "one"
#concatinating a list makes a new list
print(L + [1,2,3])
print(L)

#let's add memmbers in a list
first,last = input("What's your name(both): ").split()
age = input("How old are you? ")

Student = [] #An empty list that adds items first, last and age as memmbers

Student.append(first) #type specific operation, adds an item to the end of a list
Student.append(last)
Student.append(age)
print(Student)

#deleting items i a list
print(L)
L.pop(0) #deletes a specified item in a list, in this case, an item at index 0 which is "one" will be deleted
print(L)

#sorting members of a list
S = [4,1,3,2]
S.sort()
print(S)

#reversing members of a list
S.reverse()
print(S)

#lists have no fixed size however, python does'nt allow referencing of items outside the list
#print(S[44]) #expected error message

        #NESTIN IN LISTS >> we can nest lists with other data types ie tuples, dictionaries and other lists
M = [
    [1,2,3],
    [4,5,6],
    [7,8,9]]
print(M)

#Extracting members of a list
a=M[0]    #extacting first member list of list M
print(a)  #expect [1,2,3]

b=M[0][2]  #extracting 3rd item in the first member list of list M
print(b)   #expect 3


#Matrix comprehensions >>> getting members of a list in a matrix row method
r1 = [row[0] for row in M] #extracts the first column item of list m, expect:[1,4,7]: give me row 0 for each row in matrix M
print(r1)

r2 = [row[0] + 2 for row in M] #adds 1 to each item in column 0 >> expect [3,6,9]
print(r2)

#creating a list from a word
name = "mona"  #expect ['m','o','n','a']
l2 = [i*1 for i in name]
print(l2)

#filtering out odd numbers in a matrix
k = [row[0] for row in M if row[0] % 2 == 0]
print(k)

#collecting diagonals form a matrix
z = [M[i][i] for i in  [0,1,2]]
print(z)

#printing the other diagonal
x = [M[i][i] for i in [-3,-2,-1]]
print(x)

#A generator of row sums
g = [sum(row) for row in M]  #expect [6, 15, 24]
print(g)

#usin built in map function to calculate the sum of rows in a matrix list
zr=list(map(sum, M))
print(zr)

#Using comprehension to create dictionaries and sets using a list
p = {sum(row) for row in M}  #creating sets from sum of rows, expect {224,6,15}
print(p)

#creating key value items from row sums
c = {i : sum(M[i]) for i in range(3)}
print(c)


     


