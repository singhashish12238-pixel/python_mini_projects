print("calculator of 2 number can do (sum , multiply->mul, subtract->sub,division->div , sqrt ,exit)")
def sum():
    a = int(input("Enter the first no.: "))
    b = int(input("Enter the sec no. : "))
    return a+b 
def sub():
    a = int(input("Enter the first no.: "))
    b = int(input("Enter the sec no. : "))
    return a-b 
def mul():
    a = int(input("Enter the first no.: "))
    b = int(input("Enter the sec no. : "))
    return a*b 
def div():
    a = int(input("Enter the first no.: "))
    b = int(input("Enter the sec no. : "))
    try:
        print(a/b)
    except  ZeroDivisionError as v:
        print(v)
def squareroot():
    a = int(input("Enter the first no.: "))
    if(a<0):
        print("invalid cannot find squareroot of negative , try again..")
    else:
        sqroot = (a)**(1/2)
        print(sqroot)

while True :
    op = input("enter the operation : ").lower()

    if(op == "sum"):
        print(sum())
    elif(op == "sub"):
        print(sub())
    elif(op == "mul"):
        print(mul())
    elif(op == "div"):
        print(div())
    elif(op == "squareroot"):
        print(squareroot())
    if op == "exit":
        break

