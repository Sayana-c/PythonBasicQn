#zero division error is a built in python error that occurs when diving by 0.
try:
    a=int(input("Enter a:"))
    b=int(input("Enter b:"))
    print(a/b)
except ZeroDivisionError:
    print("Error: cannot divide by zero")