#Raise Error by Creating Custom Exception Class
class insufficientBalance(Exception):
    pass
class bank:
    def __init__(self,balance):
        self.balance= balance
    def withdraw(self,amt):
        if amt>self.balance:
            raise insufficientBalance("Bank balance is insufficient")
        self.balance=self.balance-amt
        print("withdrawn:",amt,"remaining balance:",self.balance)

try:
    a= bank(500)
    a.withdraw(200)
except insufficientBalance as e: #store the error mdg inside a variable called e
    print("Error:",e)
    
#Raise Error Without Creating Custom Exception Class  
class Bank:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amt):
        if amt > self.balance:
            raise Exception("Insufficient Balance!")
        self.balance -= amt
        print("Withdrawn:", amt, "| Remaining:", self.balance)

try:
    b = Bank(500)
    b.withdraw(800)
except Exception as e:
    print("Error:", e)
    
#InvalidPasswordError
#NegativeNumberError
