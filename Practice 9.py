# 9. Check whether the given number is a prime number.

num=int(input("ENTER THE NUMBER:: "))

for i in range(2,num):
    if(i%num==0):
        print(f"THE GIVEN NUMBER IS NOT A PRIME NUMBER ")
    else:
        print(f"GIVEN NUMBER IS PRIME {num}")