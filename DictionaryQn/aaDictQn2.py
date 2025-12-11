#squares of num
squares={}
n=int(input("Enter number of elements:"))
for i in range(n):
    key=int(input("Enter key"))
    value= key**2
    squares[key]=value
print(squares)

#list to dict
names=['rhea','sayana', 'anu']
age=[22,23,24]
det={names:age for names,age in zip(names,age)}
print(det)

#
dict1={}
n=int(input("Enter how much keys:"))
for i in range (1,n):
    key=input("Enter keys:")
    value=input("Enter values:")
    dict1[key]=value
    
#Dict merge
dict1={}
dict2={}

n=int(input("Enter number of elements:"))
for i in range (1,n+1):
    key= input("Enter key:")
    value=input("Enter value:")
    dict1[key]=value
    
for j in range (1,n+1):
    key=input("Enter key:")
    value=input("Enter value:")
    dict2[key]=value
    
mergedDict=dict1.copy()
mergedDict.update(dict2)
print(mergedDict)