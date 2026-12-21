'''
Inheritance : Inheritance is an OOP Concept Where One Class can Acquire the Properties and methods of another class .
'''

#Parent Class
class Person:

    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age

    def display_person(self):
        print(f"Person Name : {self.Name}")
        print(f"Person Age : {self.Age}")

#Child Class
class Student(Person):

    def __init__(self,Name,Age,stdDepartment,stdRollNo):
        super().__init__(Name,Age)
        self.stdDepartment=stdDepartment
        self.rollNo=stdRollNo

    def display_student(self):
        print(f"Student Department : {self.stdDepartment}")
        print(f"Student Roll : {self.rollNo}")


s1=Student("VGK",20,"CSE",101)
s1.display_person()
s1.display_student()