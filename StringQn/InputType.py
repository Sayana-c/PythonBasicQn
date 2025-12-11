input1=input("Enter the input value:")
if input1.isdigit():
    input1=int(input1)
    
else:
    try:
        input1=float(input1)
    except ValueError:
        pass
    
print("Type of input is", type(input1))