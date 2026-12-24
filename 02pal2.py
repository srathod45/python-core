sentense = input("Enter a sentence:").strip()
clean = sentense.lower().replace(" ","")
if clean == clean[::-1]:
    print("Pelindrome")
else:
    print("Not a Pelindrome")


