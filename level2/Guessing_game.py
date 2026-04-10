import random
secret = random.randint(1,100)
print("Let's Start the game")
print("I have selected a number between 1 and 100")

while True:
    try:
        guess = int(input("Enter the Number you guess:"))
        if guess < secret:
            print("Too less")
        elif guess > secret:
            print("Too hight")
        else:
            print("You guessed the correct number!!")
            break
    except Error:
        print("please enter a valid Number!!")