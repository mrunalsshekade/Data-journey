# get a low and high number range
#let computer choose a random number
#let the player have 7 chances
#tell if the guess is too high or too low

import random

low = int(input("Enter a low bound: "))
high = int(input("Enter a high bound: "))

num = random.randint(low, high)
ch = 7  #total chances
gc = 0 #guess counter

while gc<ch:
    gc += 1
    guess = int(input("Enter your guess: "))

    if guess == num:
        print("your guess is correct. ")
        break
    elif guess > num:
        print("thats high, try a lower number")
    elif guess < num:
        print("that's low, try a higher number")

else:
    print("better luck next time. the number was "+ str(num))