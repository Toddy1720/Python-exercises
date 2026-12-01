#Pyramid pattern: Using nested loops, print a centered pyramid of * with 5 rows(1,3,5,7,9)
#• for i in ...: Creates a loop and uses a temporary counter variable named i to keep track of the current number on each pass.
#• range(1, ...): Tells Python to start counting at 1 instead of its usual default of 0.
#• rows + 1: Sets the stopping point. Because Python's range() function always stops one number before the end value you give it, adding + 1 ensures the loop actually includes the final number stored in rows.
#Sets the stopping point. Because Python's range() function always stops one number before the end value you give it, adding + 1 ensures the loop actually includes the final number stored in rows.

r = 5
for i in range(1, r + 1):
    for _ in range(r - 1):
        print(" ", end="")
    for _ in range(2 * i - 1):
        print("*", end="")
    print()