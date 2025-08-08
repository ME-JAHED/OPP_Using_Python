class Animal:
    def __init__(self,name) -> None:
        self.name=name
    def animal_sound(self):
        return "every animal has their own sound"
class Dog(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    def animal_sound(self):
        print("bough bough")
class Cat(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    def animal_sound(self):
        print("meow meow")
class Cow(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    def animal_sound(self):
        print("hamba hamba")
    
my_dog=Dog("red")
my_cat=Cat("bule")
my_cow=Cow("rani")
animals=[my_dog,my_cat,my_cow]
for animal in animals:
    animal.animal_sound()