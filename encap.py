class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks   # private variable
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")
    def get_marks(self):
        return self.__marks
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.__marks)

s1 = Student("Ram", 85)
s1.set_marks(95)     
s1.set_marks(150)    
s1.display()