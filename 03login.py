correct_user = "admin"
correct_pass = "sppu3"
username = input("Enter Username:").strip().lower()
password = input("Enter Password:")
if username == correct_user and password == correct_pass:
    print("Login Successful")
elif username == correct_user and password != correct_pass:
    print("Password Incorrect")
else:
    print("User Not Fount")


