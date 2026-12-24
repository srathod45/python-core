word = input("Enter a word:").strip()
rev = ""
for ch in word:
    rev = ch+rev
print(rev)