class Bank:
    def __init__(self,holder_name,initial_deposit) -> None:
        self.holder=holder_name #public attribute
        self.__balance=initial_deposit #private attribute
        self._branch ="dhakd" #protected attribute
    def get_balance(self):
        return self.__balance

jahed = Bank("jahed",10000)
print(jahed.get_balance())