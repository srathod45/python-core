word = input("Enter A Word/ Sentense:").strip().lower()
count = 0 
for ch in word:
    if ch in "aeiou":
        count = count+1 
print ("Total Vowels:",count)

