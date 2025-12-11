a=int(input("Enter a number:"))
b=True
for i in range (2,a):
    if(a%i==0):
        b=False
        break
        
        
if b==False:
    print(a," is not a prime number")
           
else:
    print(a ,"is a prime number")
    

