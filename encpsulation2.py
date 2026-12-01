class Student:

    def __init__(self, name, __marks):
        self.name = name
        self.__marks = __marks

    @property # treat method as variables
    def marks(self):
        return self.__marks
    
    @marks.setter
    def marks(self, new_marks):
        if not 0 <= new_marks <= 100:
            print("Invalid Marks")
            return 
        self.__marks = new_marks

s1 = Student("Aditya", 100)
print(s1.name)
print(s1.marks)

s1.marks = 99

print(s1.marks)