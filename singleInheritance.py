'''
Single Inheritance is a type of Inheritance where one child absorb the features of one parent class (base class).
'''

class Student:
    def __init__(self,stdName,stdRollNumber):
        self.stdName=stdName
        self.stdRollNumber=stdRollNumber

    def display_student(self):
        print(f"Student Name :{self.stdName}")
        print(f"Student Roll Number : {self.stdRollNumber}")

class Result(Student):
    def __init__(self,stdName,stdRollNumber,stdMarks):
        super().__init__(stdName,stdRollNumber)
        self.stdMarks=stdMarks

    def display_result(self):
        self.display_student(self)
        print(f"Student Mark :{self.stdMarks}")

std=Result("VGK",101,90)