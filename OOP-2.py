"""class laptop:
    def __init__(self):
        print("Hello, I'm the constructor __init__ method which gets called on just creating an object")
    def display(self):
        print("Display")

hp = laptop()
__init__ function is in-built function which is present in the class (if created) and gets called on just
creating an object
"""
class laptop:
    def __init__(self):
        self.price = 0
        self.ram = ""
        self.processor = ""
    def display(self):
        print("Price:",self.price)
        print("Processor:",self.processor)
        print("ram:",self.ram)

hp = laptop()
hp.ram= "8gb"
hp.price=14000
hp.processor = "i5"
hp.display()

