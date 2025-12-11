#Invalid value
try:
    a=int(input("Enter a:"))
    print("You entered:",a)
except ValueError:
    print("Invalid response!!")