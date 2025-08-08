from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def eat(self):
        pass
    @abstractmethod
    def move(self):
        pass
class Monkey(Animal):
    def __init__(self,name) -> None:
        self.category="monkey"
        self.name=name
        super().__init__()
    def eat(self):
        print(f"i eat banana")


lucky =Monkey("Lucky")
lucky.eat()