import random

computer = random.choice([0,1,2])
choose = input("Enter your choice : ")
choices = {"s" : 0 , "w" : 1 ,"g" :2}
reversedict = {0 :"snake" , 1 : "water" , 2 : "gun"}

you = choices[choose]
print(f"you choose {reversedict[you]}")
print (f"computer choose {reversedict[computer]}")

if choose not in choices:
    print("Invalid input !!")
    exit()
if(computer == you):
    print("its a ,DRAW!!")
else:
    if((you == 0 and computer == 1) or (you == 1 and computer == 2) or (you == 2 and computer == 0 )):
        print("you WON!!!")
    elif((you == 1 and computer == 0) or (you == 2 and computer == 1) or (you == 0 and computer == 2 )):
        print("you LOOSE!!!, try again")
    else:
        print("something went wroong")
