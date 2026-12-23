word = input("Enter a Word:").strip().lower()
rev = word[::-1]
print("Reversed:", rev)
if word == rev:
    print("Pelindrome")
else:
    print(" Not a Pelindrome")