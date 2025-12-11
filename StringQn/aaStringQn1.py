#Reverse words in a string
word1= "I never give up$"
print(word1[::-1])

word=word1.split()
rev= word[::-1]
print(rev)
print(" ".join(rev))

#Count occurance of each character
count1={} #hello
for i in word1:
    if i==" ":
        continue
    elif i in count1:
        count1[i]= count1[i]+1
    else:
        count1[i]=1
print(count1)
#palindrome
w1="mom"
w2="mom"
if w2==w1[::-1]:
    print("given words are anagram")
else:
    print("given words not anagram")
    
#remove spcl char, spaces
clean=""
for i in word1:
    if i.isalnum():
        clean=clean+i
print(clean)

#remove vowels with another character
result=""
for i in word1:
    if i in "aeiou":
        result= result+"*"
    else:
        result=result+i
print(result)
    

    
    

    
    
    