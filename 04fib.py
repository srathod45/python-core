num = int(input("Enter a Number:"))
a = 0 
b = 1
for i in range (num):
    print(a , end=" ")
    next_num= a + b 
    a = b
    b = next_num


