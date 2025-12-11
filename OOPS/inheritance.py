#single inheritance
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

a = Animal()
d = Dog()

a.sound()
d.sound()

#multiple inheritance
class Father:
    def f(self):
        print("Father method")

class Mother:
    def m(self):
        print("Mother method")

class Child(Father, Mother):
    pass

c = Child()
c.f()
c.m()

