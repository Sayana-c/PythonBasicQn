a=int(input("Enter a number:"))
number=a
rev=0
while a>0:
    Last= a%10
    rev=rev*10+Last
    a= a//10
    
print("Reverse of number", number, "=", rev )

