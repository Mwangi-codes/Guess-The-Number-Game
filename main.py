import random
import time

number = random.randint(1, 100)

def intro():
    print("May I ask for your name?")
    global name
    name = input()
    print(name, ", we are going to play a game. I am thinking of a number between 1 and 100")
    if (number % 2 == 0):
        x = 'even'
    else:
        x = 'odd'
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead. Guess!!")
    
def pick():
    global number
    guesses = 0
    guess = None
    while guesses < 6:
        time.sleep(.25)
        enter = input("Guess: ")
        try:
            guess = int(enter)
            if guess <= 100 and guess >= 1:
                guesses = guesses + 1
                if guesses < 6:
                    if guess < number:
                        print("The number guessed is too low")
                    if guess > number:
                        print("The number guessed is too high")
                    if guess != number:
                        time.sleep(.5)
                        print("Try Again")
                    if guess == number:
                        break
            # fixed range check
            elif guess > 100 or guess < 1:
                print("Silly Goose! That number isn't in the range. Try again.")
                time.sleep(.25)
                print("Please pick a number between 1 and 100")
                
        except:
            print("I don't think that", enter, "is a number. Sorry")
            
    if guess == number:
        guesses = str(guesses)
        print("Good Job, {}. You guessed my number in {} guesses".format(name, guesses))
        
    if guess != number:
        print("Nope. The number I was thinking of was {}".format(str(number)))
        
    playAgain = input("Do you want to play again? (yes/no): ")
    if playAgain.lower() in ['yes', 'y']:
        number = random.randint(1, 100)   # assign to the global 'number' (global declared above)
        intro()
        pick()

intro()
pick()