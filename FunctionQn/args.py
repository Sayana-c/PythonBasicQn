#*args means: A function can accept any number of positional arguments.

#SUM OF ALL ARGS
def sum(*args):
    s=0
    for i in args:
        s=s+i
    print(s,":is the sum of all args")
    
    
    
sum(2,4,6,1)


#FIND MAX WITHOUT max()
def maxi(*args):
    m=args[0]
    for i in args:
        if i>m:
            m=i
    print(m,":is the max")
maxi(3,5,1,7,2)


#JOIN STRING
def str(*args):
    str=""
    for i in args:
        str= str+ " " +i
    print(str)
str("I", "never","give","up")        
        
        