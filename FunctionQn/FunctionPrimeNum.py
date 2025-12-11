def prime(num):
    for i in (2,num):
        if num%i==0:
            print("Given number is not prime")       
        else:
            print("Given number is prime")
        return
num=int(input("Enter number:"))
prime(num)


