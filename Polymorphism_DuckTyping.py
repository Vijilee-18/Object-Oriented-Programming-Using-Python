'''
Duck Typing Focuses on What an Object can do rather than what type of Object it is. 
'''

class Laptop:
    def __init__(self,brand,ram):
        self.brand=brand
        self.ram=ram

    def start(self):
        print("Laptop is running")

    def perform_task(self):
        print("Laptop is executing a programming task.")

class Mobile:
    def __init__(self,brand,battery):
        self.brand=brand
        self.battery=battery

    def start(self):
        print("Mobile is Starting")

    def perform_task(self):
        print("Mobile is running mobile applications.")

class SmartWatch:
    def __init__(self,brand,battery):
        self.brand=brand
        self.battery=battery

    def start(self):
        print("Smart Watch is Starting")

    def perform_task(self):
        print("Smart Watch is Tracking Fitness Activities.")


class GamingConsole:
    def __init__(self,brand,storage):
        self.brand=brand
        self.storage=storage

    def start(self):
        print("Gaming Console is Starting")

    def perform_task(self):
        print("Gaming console is running games.")

def start_device(device):
    device.start()

def execute_task(device):
    device.perform_task()

laptop = Laptop("Dell", 16)
mobile = Mobile("Samsung", 5000)
watch = SmartWatch("Apple", 300)
console = GamingConsole("Sony", 1)

laptop.start()
laptop.perform_task()

watch.start()
watch.perform_task()