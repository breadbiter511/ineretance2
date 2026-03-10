class Car():
    def __init__(self,model,age):
        self.model = model 
        self.age = age
    def display(self):
        print("the name is",self.model )
        print("the age is",self.age)

class Toyota(Car):#child of person class
    def __init__(self,model ,age,colour,driver):
        Car.__init__(self,model,age)#taking from person class(name and age are already in person class)
        self.colour = colour
        self.driver = driver

ST1 = Toyota("ae86",40,"white","sean")
ST1.display()

ST2 = Toyota("supra",10,"yellow","paul")
ST2.display()