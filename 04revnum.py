rev = 0 
num = int (input("Enter a Number:"))
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit 
    num = num  // 10 
print(rev)
