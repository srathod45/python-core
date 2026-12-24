text = input("Enter a sentense:").strip().lower()
print("total characters:",len(text))
count = 0 
for ch in text:
    if ch in "aeiou":
        count = count+1
print("Totsl Vowels:", count)   
     


