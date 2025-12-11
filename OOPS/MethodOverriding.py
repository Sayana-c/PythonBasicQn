class Vehicle:
    def start(self):
        print("Vehicle starting")

class Car(Vehicle):
    def start(self):
        print("Car starting")

v = Vehicle()
c = Car()

v.start()
c.start()

#super() is used to call the parent class methods from the child class.
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, dept):
        super().__init__(name)
        self.dept = dept

    def show(self):
        print(self.name, self.dept)

s = Student("Rhea", "CSE")
s.show()
