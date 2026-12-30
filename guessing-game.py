import random

secret = random.randint(1, 20)
tries = 0

while tries < 3:
    guess = int(input("Guess a number from 1 to 20: "))
    tries += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct!")
        print("It took you", tries, "tries.")
        break

if guess != secret:
    print("Out of tries! The secret number was", secret)


# 
#  Here's the line-by-line breakdown:

#   - Line 1 import random — brings in Python's random module so we can generate random numbers.
#   - Line 3 secret = random.randint(1, 20) — picks a random whole number between 1 and 20
#   (inclusive) and stores it in secret.
#   - Line 4 tries = 0 — sets a counter to 0; we'll add 1 each time the player guesses.
#   - Line 6 while True: — starts an infinite loop that keeps running forever... until we hit a
#   break inside it.
#   - Line 7 guess = int(input("Guess a number from 1 to 20: ")) — input(...) shows the prompt
#   and reads what the player types as text; int(...) turns that text into a number and stores it
#    in guess.
#   - Line 8 tries += 1 — adds 1 to tries (same as tries = tries + 1); one more guess has been
#   made.
#   - Line 10 if guess < secret: — checks if the player's guess is smaller than the secret
#   number.
#   - Line 11 print("Too low") — tells the player their guess is too low.
#   - Line 12 elif guess > secret: — otherwise, checks if the guess is bigger than the secret
#   number.
#   - Line 13 print("Too high") — tells the player their guess is too high.
#   - Line 14 else: — if neither "too low" nor "too high" was true, the guess must equal the
#   secret.
#   - Line 15 print("Correct!") — tells the player they got it.
#   - Line 16 print("It took you", tries, "tries.") — shows how many guesses it took.
#   - Line 17 break — exits the while loop, so the program ends.
#   Note: the indented lines (7–17) are inside the loop, so they repeat on every guess. 
#es chemtvisaa

# #what changed:
# line 6 - while true: to while tries < 3
# before the loop could run forever,now it only repeats while fewer or 3 guesses have been made,after the third try loop stops automatically.
#  line 19-20 - after the loop there is added : if guess !=secret
#  print("Out of tries! The secret number was", secret)
#  if player guesses the number the 'break' (17) ends the loop with 'guess==secret',so 'if' is skipped.if the player uses all 3 tries and cant guess,the loops ends on its own with 'guess != secret' and it shows the number.

#ase gamoitans
# Guess a number from 1 to 20: 2
# Too low
# Guess a number from 1 to 20: 3
# Too low
# Out of tries! The secret number was 18