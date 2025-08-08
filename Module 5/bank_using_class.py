class Bank:
    def __init__(self,balance):
        self.balance = balance
        self.minimum_withdrow = 100
        self.maximum_withdrow = 100000
    def get_balance(self):
        print(f"YOUR BALANCE NOW : {self.balance}") 
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
    def withdrow(self,amount):
        if amount<self.minimum_withdrow:
            print(f"YOU CAN NOT WITHDROW LESS THEN {self.minimum_withdrow}")
        elif amount>self.maximum_withdrow:
            print(f"YOU CAN NOT WITHDROW MORE THEN {self.maximum_withdrow}")
        else:
            self.balance-=amount
            print(f"HEAR IS YOUR MONEY : {amount}")
            print(f"YOUR BALANCE AFTER WITHDROW : {self.balance}")


dhaka_bank = Bank(10000)
dhaka_bank.withdrow(100)
dhaka_bank.deposit(1000)
dhaka_bank.get_balance()
