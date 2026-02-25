# 7. Calculate and print the factorial of every number from 1 to n.

num=int(input("ENTER THE NUMBER "))
num1=1
for i in range(1,num+1):
    num1=i*num1
    print(f"FACTORIAL OF {i}! = {num1}")