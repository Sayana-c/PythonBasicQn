def RecFactorial(num):
    if num==0 or num==1:
        return 1
    else:
        
        return num*RecFactorial(num-1)


num=int(input("Enter number:"))
RecFactorial(num)
print(RecFactorial(num))