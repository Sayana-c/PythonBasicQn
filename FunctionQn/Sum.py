def sumofList(num):
    count=0
    for i in num:
        count=count+i
    print(count,"is the sum of all elements in the list")

ele=int(input("How many elements in the list:"))
num=[]
for i in range(ele):
    n=int(input("Enter number:"))
    num.append(n)
sumofList(num)
    