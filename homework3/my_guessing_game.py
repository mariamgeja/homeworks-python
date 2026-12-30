secret = 7
tries = 0

number = int(input("Enter your number: "))
tries = tries + 1


while number != secret:
    if number > secret:
        print("Too high")
    if number < secret:
        print("Too low")    
    number = int(input("Enter your number: "))
    tries = tries + 1 #es maklda aq

    

# if number == secret: # es zedmetad mewera

print("Correct!")

word = "try" if tries == 1 else "tries" # agentma es xazi damamatebina 'it took you 1 tries' gramatikulad araswori iyo
print("It took you" ,tries, word)