num = int(input("Enter a Number: "))
if num < 0:
    print("Invalid input")
else:
    a = 1
    for i in range (1, num+1):
        a = a*i
    print(a)
