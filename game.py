print("Welcome to the number guessing game!")
    
num = int(input("Guess a number from 1-10: "))

if num > 10 or num < 1:
    print("I said a number between 1 and 10! Try again!")
elif num == 3:
    print("Correct!")
else:
    print("Incorrect number!")
