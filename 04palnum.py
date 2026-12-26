rev = 0 
num = int(input("enter a number:"))
original = num 
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit 
    num = num  // 10 
if original == rev:
    print("Pelindrome")
else:
    print("Not A Pelindrome")