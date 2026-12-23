#exercise 1
name = "Mariami"
age = 21
height = 1.63
coded_before = True

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(coded_before, type(coded_before))

#exercise 2
wallet = 50
coffee = 6
sandwich = 9
wallet = wallet - coffee - sandwich
print("left in wallet -",wallet,"laris")
print("I could buy",wallet//coffee,"many more coffees")
print("I would have",wallet%coffee,"laris left.")


#exercise 3
print(10>3) #true
print(10==10.0) #true
print("10"==10) #false
print(7 != 7) #false
print(3>=3) #true
print(5%2==1) #true

#exercise 4
number = int(input("write a whole number "))
if number%2 == 0:
    print("the number is even")
else:
    print("the number is odd")


    #exercise 5
km = int(input("how many kms is the ride? "))
if km <= 2:
    print("the fare is 3 laris")
else:
    print("the fare is",3 + (1.5*(km-2)), "laris")

    #bonus
t = float(input("what is the temperature? "))
rain = input("Is it raining? ")

if t >= 20:
    outfit = "you can wear a T-shirt"
elif t >= 10:
    outfit = "wear a jacket"
else:
    outfit = "wear a warm coat"


if rain == "yes":
    outfit = outfit + " and take an umbrella" 
# else: outfit = ""

    
print(outfit)

#სფეისები მქონდა ზედმეტად გამოყენებული,59-ე ხაზი წასაშლელი მქონდა.
