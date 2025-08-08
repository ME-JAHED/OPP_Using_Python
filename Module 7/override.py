class Person:
    def __init__(self,name,age,hight,weight):
        self.name=name
        self.age=age
        self.hight=hight
        self.weight=weight
    def eat(self):
        print("eat every thing")
class Cricketer(Person):
    def __init__(self, name, age, hight, weight):
        super().__init__(name, age, hight, weight)
    def eat(self):
        print('vagetable')

shakib=Cricketer("sakib",36,68,91)
shakib.eat()