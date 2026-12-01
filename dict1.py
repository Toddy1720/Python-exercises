#Create and read: Make a dictionary for a person with name, age, and city. Print each value using its keys
D = {"name":"mercy", "city": "kericho", "age": 27}
print(D["name"], end=" ")
print(D["age"], end=" ")
print(D["city"], end=" ")

#Add and update: Start with {"Apple":5, "banana":3}. add "orange":7, change "apple" to 10 and print result
F = {"apple":5, "banana":3}
F["orange"] = 7
F["apple"] = 10
print(F, sep="\n")

#Remove items: from a dictionary of 4 items, remove one with del and another with pop(). print what pop() returns
S = {"one":1, "two":2, "three":3, "four":4}
S.pop("two")
print(S)
del(S["one"])
print(S)

#Loop through it: Given a dictionary of 5 students and their scores, print each as (Ana: 85) using 'for' loop
students = {"pete":67, "josh":85, "mary":54, "wayne":92, "ron":88}
for i in students:
    print(students.items())

