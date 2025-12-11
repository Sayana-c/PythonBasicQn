# __init__ is used To initialize (set) values when the object is created

#STUDENT CLASS
class student:
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    
    def view(self):
        print("Hi I'm ", self.name ," of ",self.age," coming from ",self.place)
    
student("sayana", 22, "Kerala").view()

#EMPLOYEE CLASS
class employee:
    def __init__(self,id,name,designation,salary):
        self.id=id
        self.name=name
        self.designation=designation
        self.salary=salary
        
    def details(self):
        print("ID:", self.id, "name:", self.name,"designation:", self.designation, "salary:", self.salary)

e1=employee(201, "sasi" , "Tahsildar", 60000)
e2=employee(203, "raman", "Village officer", 55000)
e3=employee(207, "vivek", "pune", 12000)
e1.details()
e2.details()
e3.details()     