# 6. Calculate and print the factorial of a given number.

num3=int(input("enter the number which you want to find the factorial:: "))
num4=1
for i in range(1,num3+1):
    num4=i*num4
print(f"THE FACTOIAL OF {num3} is == {num4}")
