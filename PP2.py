#Practice problem 2
class fruit:
    def __init__(self):
        self.color = ""
    def display(self):
        print("Colour of the fruit: ", self.color)
apple = fruit()
apple.color = "Red"
apple.display()
