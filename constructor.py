# special function that is automatically call when object is created written as __init__()

class Student:

    def __init__(self, name, rollno, marks):

        self.name = name    # s1.name = "Aditya"
        self.rollno = rollno
        self.marks = marks

    def printhello(self):
        print("hello")

    def printdetails(self):
        print(f"Name: {self.name}")
        print(f"Rollno: {self.rollno}")
        print(f"Marks: {self.marks}")

s1 = Student("Aditya", 1, 100)

print(s1.name)
print(s1.rollno)
print(s1.marks)

print(s1.printhello())

# instance unique for each object
s2 = Student("Pari", 2, 99) # instance variable they are with self they are distinct
print(s2.printdetails())