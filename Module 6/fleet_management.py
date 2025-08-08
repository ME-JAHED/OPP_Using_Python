class Company:
    def __init__(self,name,address):
        self.name=name
        self.bus=[]
        self.routes=[]
        self.driver=[]
        self.counter=[]
        self.manager=[]
        self.supervisors=[]
class Driver:
    def __init__(self,name,license,age):
        self.license=license
        self.name=name
        self.age=age
class Counter:
    def __init__(self) -> None:
        pass
class Passenger:
    pass
class Supervisors:
    pass