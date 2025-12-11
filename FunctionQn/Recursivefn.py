#print numbers from 1 to N
def num(n):
    if n==0:
        return
    num(n-1)
    print(n)
num(5)

#print numbers from N to 1
def nums(n):
    if n==0:
        return
    print(n)
    nums(n-1)
nums(4)

#sum of 1 to N
def sums(n):
    if n==1:
        return 1
    return n + sums(n-1)
print(sums(3))

#reverse a string
def rev(w):
    if w=="":
        return ""
    return (rev(w[1:])+w[0])
    
print(rev("sayana"))

#Fibbonnacci
#Power of a number