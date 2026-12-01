#Word frequency# analyzer: Take a sentense with punctuation and mixed case, remove punctuation, count each word and print the top 3 most common words
import string
sen= input("Sentense: ")

for i in string.punctuation:
    sen = sen.replace(i, "")
count = {}
for w in sen.upper().split():
    count[w] = count.get(w, 0) + 1
    
ranked = sorted(count.items(), key=lambda pair: pair[1], reverse=True)
for word, c in ranked[:3]:
    print(word, c)














        
    
    
    