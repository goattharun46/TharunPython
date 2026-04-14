class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def get_grade(self):
       if self.marks>=90:return'A'
       elif self.marks>=80:return 'B'
       else:return'c'
s1=student('priya',17,92)
s2=student('Arjun',16,85)