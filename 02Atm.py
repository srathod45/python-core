balance = 5000
amount = int(input("Enter an Amount to withdraw:"))
if amount<=0:
    print("Invalid Amount")
elif amount > balance:
    print ("Insufficient Balance")
else:
    balance = balance- amount
    print("Withdrawal successful")
    print("Remaining Balance:", balance)

