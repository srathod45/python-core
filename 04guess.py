secret = 9  
while True:
    guess= int(input("Guess (1-10):"))
    if guess < 1 or guess > 10:
        print("Enter between 1-10")
        continue
    elif guess == secret:
        print("Congratulations ! You Won")
        break
    elif guess < secret:
        print("Too Low")
    else:
        print("too High")

