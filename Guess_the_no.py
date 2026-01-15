import random

randomno = random.randint(1,50)
a = -1
count = 0
while(a != randomno):
    a = int(input("guess the number : "))
    if(a> randomno):
        print(" high , try lower no please !!")
        count +=1
    elif(a < randomno):
        print("low , try higher no please ")
        count +=1
print("you won!!!!")
print(f" you have guessed the number {randomno} correctly in total {count} attempt")
