# polymorphism poly means may morphism means forms
# method overloading

class Animal:

    def eat(self):
        print("Eat")
    def walk(self):
        print("walk")

class Dog(Animal):
    def walk(self):
        print("Dog walk")

class Cow(Animal):
    pass