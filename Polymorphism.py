'''
Polymorphism allows the same method name or interface to behave differently depending on the object using it .
'''

class Dog():
    def sameMethodName(self):
        print("I am a Method from Class Dog")

class Cat():
    def sameMethodName(self):
        print("I am a Method from Class Cat")

dog=Dog()
cat=Cat()

dog.sameMethodName()
cat.sameMethodName()