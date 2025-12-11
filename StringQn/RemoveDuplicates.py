string1= input("Enter a string:")
newString=""
for i in string1:
    if i not in newString:
        newString=newString+i
        
print("New String without any duplicates:", newString)

    
    