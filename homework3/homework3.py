#exercise 1
films = ["Prestige", "Rashomon", "Constantine"]
print(films[0])
print(films[2])
print(films[-1])
print(len(films))
films.append("Blade")
print(films)

films.remove("Constantine")
print(films)


#exercise 2
numbers = [10, 20, 30]
numbers.append(40) #numbers = [10, 20, 30, 40]
numbers[0] = 5 # first element will become 5 
print(numbers) # [5,20,30,40]
print(len(numbers)) # 4
print(numbers[-1]) # 40
print(10 in numbers) #error(?)

#exercise 3
names = ["Mari", "Luka", "Giorgi", "Ana"]

for invited in names:
    print("Dear",invited,", please come to my party!")

print("invited:",len(names),"people")

#exercise 4
temperatures = [4, -2, 0, 7, -5, 3, 7]
cold_days = 0
total = 0

for temp in temperatures:
    total = total + temp
    if temp < 0:
        cold_days = cold_days + 1

print("the number of cold days:",cold_days)
print("average temperature:",total/len(temperatures))


#exercise 5
number  = int(input("write a whole number: "))

while number > 0:
    print(number)
    number = number - 1

print("Go!")
#0-is shemtxvevashi marto "Go"-s dawers imitoro 48-e xazze gvaqvs number>0

#exercise 6
count = 0
total = 0

price = int(input("enter price: "))

while price != 0:
    count = count + 1
    total = total + price
    price = int(input("enter price: ")) # aq es damaviwyda damematebina da price agar icvleboda,cikli usasrulod grdzeldeboda tu 0-s ar chavwerdit pirvels.

print("count: ",count)
print("total: ",total)    

if total >= 50:
    print("New total: ",total*0.9)
else:
    print("no discount")    



