#Polymorphism
class Cat:
    def sound(self):
        print("Meow")

class Dog:
    def sound(self):
        print("Bark")

class Cow:
    def sound(self):
        print("Moo")

def animal_sound(obj):
    obj.sound()

animal_sound(Cat())
animal_sound(Dog())
animal_sound(Cow())
