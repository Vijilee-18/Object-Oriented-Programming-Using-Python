'''
Object Oriented Programming is a programming approach in which we organize our code using classes and object's .
Class : A Class is a Blueprint used to create an Object .
Object : An Object is an Instance of the Class that Contains the Variables , methods defined in the class structure .
'''

#Class Creation 
class Student:
    name="Vijilee George Kurian"
    age=20
    def method_inside_class(self):
        print("I am the Method from the Class Student .")

#Obejct Creation 
s1=Student()
s2=Student()
s3=Student()

#Accessing the Variables and method .
print(s1.name)
print(s2.age)
s3.method_inside_class()