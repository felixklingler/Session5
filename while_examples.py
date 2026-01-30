from random import randint
num = 0
while num < 10:
    print(num)
    num = num + 1

money = 1000000
it = 0
while money >0:
    spend = randint(1, 10000) #Type randint(1,10000)
    it = it +1
    print(f"iteration {it}: I am spending {spend}")
    money = money - spend

#infinite loop with escape clause
    money = 100
    it = 0

while True:
    if money < 0:
        break #escape from the while
        it = it +1
        spend = randint(-1,1)
        print(f"iteration{it}:I am spending {spend}")
        money = money - spend