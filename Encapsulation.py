'''
Encapsulation : Encapsulation is the process of combining the data and methods into a single unit while controlling access to that data .
We Classify these Member's(data and method) based on their accessibility .
public members : These are member's that can be access from any where .
protected memeber's : These are members that are used inside the classes and it's subclasses . Declared using a single underscore .Technically it can be accessed .
private member's : These are member's that is used only inside the class . Declared using a double underscore .
'''

class Employee:

    def __init__(self,empName,empDepartment,empSalary):
        self.empName=empName #Public Memeber
        self._empDepartment=empDepartment #Protected Member
        self.__empSalary=empSalary #Private Member

    def display_details(self):
        print(f"Employee Name : {self.empName}")
        print(f"Employee Department : {self._empDepartment}")
        print(f"Employee Salary : {self.__empSalary}")

    #Getter Method
    def salaryGetterMethod(self):
        return self.__empSalary

    #Setter Method 
    def salarySetterMethod(self,empSalary):
        if empSalary>0:
            print(f"Current Salary :{self.__empSalary}")
            self.__empSalary += empSalary
            print(f"Updated Salary :{self.__empSalary}")
        else:
            print("Salary Should be greater than zero")

emp=Employee("ABC","CSE",25000)
emp.display_details()
print(emp.salaryGetterMethod())
emp.salarySetterMethod(1000)