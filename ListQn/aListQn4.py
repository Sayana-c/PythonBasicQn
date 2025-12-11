#List comprehenssion
l1=[2,4,12,5,3]
squares=[x**2 for x in l1]
print(squares)

evenNum=[x for x in l1 if x%2==0]
print(evenNum)

string1="SAYANA"
low1=[j.lower() for j in string1]
print(low1)

div=[i for i in range(1,100) if i%5==0 and i%10!=0]
print(div)

word=["onion","ant","palace","elephant","phone","tap","socket"]
filtered= [x for x in word if x[0] in ["a","e","i","o","u"] ]
print(filtered)

string2="My name is sayana"
words=string2.split()
reverse1= [x[::-1] for x in words ] #we get list of reversed words
print(" ".join(reverse1))

Alphanum="Sa12ya3n6a"
result=[y for y in Alphanum if y.isdigit()]
print(result)

Words1=["sayana", "sonu", "Neeru", "Preetha"]
long=[i1 for i1 in Words1 if len(i1)>4]
print(long)