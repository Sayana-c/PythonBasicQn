num=[3,12,56,2,8,5,23,81]

#max & min
print(max(num))
print(min(num))
max1=num[0]
for i in num:
	if i>max1:
		max1=i
print(i)

#sort without builtin() 
for i1 in range(len(num)):
	for i2 in range(i1+1, len(num)):
		if num[i1]>num[i2]:
			temp=num[i2]
			num[i2]=num[i1]
			num[i1]=temp
			
print(num)

#Remove duplicates from a list
list1=[12,13,5,12,7,9,28,13]
newL=[]
search=list1[0]
for i in list1:
	if i not in newL:
		newL.append(i)
print(newL)
x=[] #List comprehension
newL1=[x.append(i) for i in list1 if i not in x]
print(x)

#Second largest number
for i2 in range(len(list1)):
	for j2 in range(i2+1,len(list1)):
		if list1[i2]>list1[j2]:
			temp=list1[i2]
			list1[i2]=list1[j2]
			list1[j2]=temp
print("Second Largest number is:", list1[1])

#Count occurance of each element
for i3 in set(list1):  #to avoid duplicates
	count=0
	for j3 in list1:
		if i3==j3:
			count=count+1
	print("No of count of",i3, "=", count)
	
			

		