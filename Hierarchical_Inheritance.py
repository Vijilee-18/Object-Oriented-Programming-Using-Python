'''
Hierarchical Inheritance is a type of Inheritance where a Parent Class is having more than one child class
'''

class Vehicle:
    def start(self):
        print("Vehicle Started")

class Car(Vehicle):
    def drive(self):
        self.start()
        print("Car is driving")

class Bike(Vehicle):
    def ride(self):
        self.start()
        print("Bike is riding")

class Bus(Vehicle):
    def transportPassengers(self):
        self.start()
        print("Bus is Transporting Passengers")

objCar=Car()
objBike=Bike()
objBus=Bus()

objCar.drive()
objBike.ride()
objBus.transportPassengers()