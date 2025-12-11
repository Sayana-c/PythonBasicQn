a=int(input("Enter a number:"))


if(a==0):
    print("Factorial of a is : ", 1)
else:
    fact=1
    for i in range(1,a+1):
        fact=fact*i
print("Factorial of a is : ", fact)
        