# 5. Print the multiplication table of a given number.


print("table")

num1=int(input("enter the number of table"))
num2=int(input("enter the ending of table"))

for i in range(1,num2+1):
    print(f"{num1}X{i}={num1*i}")

