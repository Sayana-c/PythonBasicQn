#Anagram
a="silent"
b="listen"
if sorted(a)==sorted(b):
    print("given string is anagram")
else:
    print("given string is not anagram")

#convert each word's first letter to uppercase
c="I never give up"
new=" "
res= c.split()
for i in res:
    new= new + i[0].upper() +i[1:] + " "
print(new)

#longest word in the sentance
longest=""
for k in res:
    if len(k)>len(longest):
        longest=k
print(longest, "- is the longest word")

# reverse each word in a sentance
sentance="I'm stronger than you ever think"
rev= sentance.split()
result=""
for i in rev:
    result=result + " " + i [::-1]
print(result)
    
    
    
    


    
        
    
    