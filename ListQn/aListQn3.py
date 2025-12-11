#List merge
a=[2,45,12,65,3]
b=[34,12,65,3,8,7]
a.sort()
b.sort()
print(sorted(a+b))

#reverse list
l1=[]
n=int(input("Enter how many numbers:"))
for i in range(n):
    num=int(input("Enter numbers:"))
    l1.append(num)
    
print("List values are:", l1)

rev= l1[::-1]
print(rev)

#remove duplicates
l1=[]
n=int(input("Enter how many numbers:"))
for i in range(n):
    num=int(input("Enter numbers:"))
    l1.append(num)
    
print("List values are:", l1)

d=[]
for i in l1:
    if i not in d:
        d.append(i)
    else:
        pass
print("List without duplicates:", d)

#List sort
a=[3,7,12,34,19,42]
b=[]
for i in range(len(a)):
    for j in range(i+1, len(a)):
        if a[i]>a[j]:
            temp=a[i]
            a[i]=a[j]
            a[j]=temp
        

print(a)   