#Remove duplicates: given [1,2,3,4,4,5], create a list with duplicates removed while keeping the original order
L = [1,2,3,4,4,5]
L2 = []

for i in L:
    if i not in L2:
        L2.append(i)
print(L2)

#Grade book: store 5 students' names and scores in two parralel lists. print each student with their grade(A|B|C|F), class average, and the top scorer. sort students by score
stud = [["Ann", 57],["Jasper", 78],["Petro", 56],["Oburu", 88],["Michuki", 66]]
total = 0
top = stud[0]

for name, score in stud:
    if score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
        
    print(f"{name}: {score} ({grade})")
    total += score
    
    if score > top[1]:
        top = [name, score]
        
print(f"\nClass average: {total} / len(stud)")
print(f"Top scorer: {top[0]} with {top[1]}")

stud.sort(key=lambda s: s[1], reverse=True)
print("\nRanking:")
for name, score in stud:
    print(f"{name}: {score}")







        
        