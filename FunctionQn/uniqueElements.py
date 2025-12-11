def uniqueEle(a):
    s=[]
    for i in a:
        if i not in s:
            s.append(i)
    print(s)
    
n=int(input("Enter number of elements"))
a=[]
for i in range(n):
    ele=int(input("Enter elements:"))
    a.append(ele)
uniqueEle(a)
    
            