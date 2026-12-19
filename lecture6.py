# random number generate game 


import random 

num = random.randint(1,10)

tries  = 0

while True:
    guess = int(input("please guess your between 1 to 10 :- "))

    if num == guess:
        tries += 1
        print("your number was right")
        break

    elif num < guess:
        print("go a little lower")
        tries += 1
    elif num > guess:
        print("please give a large number")
        tries += 1

    else:
        tries += 1
        print("your number was wrong")