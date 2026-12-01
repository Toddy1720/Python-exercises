#for loop that prints items of a list only
a=["sam","cat","nay"]

for attempt in range(1000):
    c=input("What's your name? ").lower()
    if c in a:
        print(f"Hello {c}")
        break
    else:
        print("You're not on the list")
        