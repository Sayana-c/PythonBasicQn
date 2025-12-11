#Reverse a list
list1=[2,4,8,12,8,3,1,7]
list1.reverse()
print(list1)

#Reverse each element in the list
list2=[32,12,53,71,20,22]
res=[int(str(x)[::-1]) for x in list2 ] #only string can be reversed using slicing [::-1].
print(res)

#Merge two lists and sort
result =list(list1+list2)
print(result)
result.sort()
print(result)

#Find common elements between two lists
l1=[2,21,43,16,5,34,26]
l2=[13,46,2,8,16,21,38]
com= [i for i in l1 if i in l2]
print(com)

#Separate even and odd numbers into different lists
even=[i1 for i1 in list1 if i1%2==0]
odd=[i2 for i2 in list1 if i2%2!=0]
print("even numbers", even)
print("odd numbers", odd)

#smallest$largest number
l1= [5,2,8,1]
large=l1[0]
small=l1[0]
for i in l1:
    if i>large:
        large=i
    elif i<large:
        small=i
        
print("Largest number in the list:", large)
print("smallest number in the list:", small)

#Tuple to list
tuple1=(2,45,12,76,3,5)
list1=list(tuple1)
print("Coverted list:",list1)

#List to Tuple
list1=[2,45,3,12,7]
tuple1=tuple(list1)
print("Converted tuple",tuple1)