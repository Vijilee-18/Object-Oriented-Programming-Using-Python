class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display_person(self):
        print(f"Name :{self.name}")
        print(f"Age :{self.age}")

class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary

    def display_employee(self):
        print(f"Employee Name : {self.name}")
        print(f"Employee Age : {self.age}")
        print(f"Employee Salary : {self.salary}")

class Developer(Employee):
    def __init__(self,name,age,salary,programming_language):
        super().__init__(name,age,salary)
        self.programmingLanguage=programming_language

    def display_developer(self):
        print(f"Developer Name :{self.name}")
        print(f"Developer Age :{self.age}")
        print(f"Developer Salary :{self.salary}")
        print(f"Developer Programming Language :{self.programmingLanguage}")

dev=Developer("VGK",20,50000,"Python")
dev.display_developer()
