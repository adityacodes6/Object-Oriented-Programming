# hiding implemention details

from abc import abstractmethod ,ABC

class Vehicle(ABC):
    @abstractmethod
    def engine(self):
        pass

class Car(Vehicle):

    def engine(self):
        print("how engine works")

class Bike(Vehicle):

    def engine(self):
        print("How the bike works")