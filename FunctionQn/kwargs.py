#**kwargs ,accepts any number of keyword arguments

#print all key value pair
def show(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
        
show(name="sayana", age="22", place="kannur")

#COUNT KEYWORD ARGUMENTS
def counter(**kwargs):
    count=0
    for i in kwargs:
        count=count+1
    print(count,"is the number number of arguments")

counter(subject="maths", teacher="sayana", mark=22, division=12 )

#PRINT ONLY KEYS
def keys(**kwargs):
    for i in kwargs.keys():
        print(i)
keys(Car_company= "TATA", model="Tigor", milage=15)        

#PRINT ONLY VALUES
def values(**kwargs):
    for i in kwargs.values():
        print(i)
values(Mother="Preetha", Father="Asokan", Brother="Sonukiran", Me="Sayana", Grandma="Mythili", Sister="Neeru")
        