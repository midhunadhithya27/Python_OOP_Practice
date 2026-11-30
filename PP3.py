# PRACTICE PROBLEM 3

class teacher:
    def __init__(self,name,num):
        self.name = name
        self.regnum = num
    def display(self):
        print("Name", self.name)
        print("Register Number:",self.regnum)

t1 = teacher("Alibaba",1)
t2 = teacher("Babaali",2)
t1.display()
t2.display()
