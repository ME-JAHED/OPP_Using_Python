class Family:
    def __init__(self,address):
        self.address=address
class School:
    def __init__(self,level,id) -> None:
        self.level=level
        self.id=id
class Sports:
    def __init__(self,game) -> None:
        self.game=game
class Student(Family,School,Sports):
    def __init__(self, address, level,id,game):
        Family.__init__(self,address)
        School.__init__(self,level,id)
        Sports.__init__(self,game)