# inheritance child class acquires properties form thr parent class

class Animal:
    def eat(self):
        print("Eat")

class Bird(Animal):
    def fly(self):
        print('Fly')

class Dog(Animal):
    def bark(self):
        print('Bark')

class Fish(Animal):
    def swim(self):
        print('Swim')

bird1 = Bird()
print(bird1.fly())
print(bird1.eat())