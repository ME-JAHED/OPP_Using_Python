# Base class ,parent class
class Device:
    def __init__(self,brand,price,color):
        self.brand=brand
        self.price=price
        self.color=color
    def run(self):
        return f"Running laptop {self.brand}"
class Laptop(Device):
    def __init__(self,brand,price,color,storage,memory):
        self.storage=storage
        self.memory=memory
        super().__init__(brand,price,color)
    def codeing(self):
        return f"Learing python"
    def __repr__(self) -> str:
        return f"phone: {self.brand},{self.price}"
class Phone(Device):
    def __init__(self,brand,price,color,storage,memory) -> None:
        self.storage=storage
        self.memory=memory
        super().__init__(brand,price,color)
    def work(self):
        return f"I love my phone"
    def __repr__(self) -> str:
        return f"Phone: {self.brand},{self.price}"
    

my_phone=Phone('iphone',120000,"red",128,12)
print(my_phone)
# simple inheritance