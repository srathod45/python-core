units = int(input("Enter Units used:"))
if units<0:
    print("Invalid Units")
elif units <= 100:
    bill = units * 5
    print("Total bill:", bill)
elif units <=200:
    bill = 500 + (units-100)* 7
    print("Total bill:",bill)
elif units > 200:
    bill = 500 + 700+( units - 200)*10
    print("Total Bill:", bill)
    

