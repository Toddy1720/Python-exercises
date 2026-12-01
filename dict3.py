#Keys and values: From a scores dictionary, print all names, all scores, the total of the scores and the highest score

scores = {"Ilia":20, "bob":34, "sam":40, "jane":25, "fresh":30}
total = 0
for name in scores:
    print(f"{name}: {scores[name]}")
    
for v in scores.values():
    total += v 
 
d = max(scores.values())
r = max(scores, key=scores.get)

print(f"Highest score: {d} by {r}")

print(f"TOTAL:{total}")
