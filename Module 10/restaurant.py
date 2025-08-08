from abc import ABC, abstractmethod
class Restaurant:
    def __init__(self, name, rent, menu=[]) -> None:
        self.name=name
        self.chef=None
        self.server=None
        self.manager=None
        self.order=[]
        self.menu=menu
        self.rent=rent
        self.balance=0
        self.revenue=0
        self.expense=0
        self.profit=0
    def add_employee(self, employee_type, employee):
        if employee_type == "chef":
            self.chef=employee
        elif employee_type == 'server':
            self.server=employee
        elif employee_type == 'mamager':
            self.manager=employee
    def receive_payment(self, order, amount, customer):
        if amount>=order.bill:
         self.revenue+=order.bill
         self.balance+=order.bill
         customer.due_amount = 0
         return amount-order.bill
        else:
            print("not enough money")
    def pay_expense(self, amount, description):
        if amount<=self.balance:
            self.expense+=amount
            self.balance-=amount
            print(f"expense {amount} for {description}")
        else:
            print(f'not enough money to pay {amount}')
    def pay_salary(self, employee):
        if employee.salary< self.balance:
            employee.receive_selary()
    def show_employees(self):
        if self.chef is not None:
            print(f'chef: {self.chef.name} with salary {self.chef.salary}')
        if self.server is not None:
            print(f'server: {self.server.name} with salary {self.server.salary}')
    def add_order(self, order):
        self.order.append(order)


class User:
    def __init__(self, name, email, phone, address) -> None:
        self.name=name
        self.email=email
        self.phone=phone
        self.address=address

class Customer(User):
    def __init__(self, name, email, phone, address, money) -> None:
        self.wallet=money
        self.__order=None
        self.due_amount=0
        super().__init__(name, email, phone, address)

    @property
    def order(self):
        return self.__order
    @order.setter
    def order(self,order):
        self.__order=order
    def place_order(self, order):
        self.order=order
        self.due_amount+=order.bill
        print(f"{self.name} place an order with bill {order.bill}")
    def eat_food(self, order):
        print(f"{self.name} item food {order}")
    def pay_for_order(self, amount):
        pass
    def give_tips(self, tips_amount):
        pass
    def write_review(self, stars):
        pass

class Employee(User):
    def __init__(self, name, email, phone, address, salary, starting_date, department) -> None:
        self.salary=salary
        self.starting_date=starting_date
        self.department=department
        super().__init__(name, email, phone, address)
    def receive_selary(self):
        self.due=0

class Chef(Employee):
    def __init__(self, name, email, phone, address, salary, starting_date, department, cooking_item) -> None:
        self.cooking_item=cooking_item
        super().__init__(name, email, phone, address, salary, starting_date, department)

class Server(Employee):
    def __init__(self, name, email, phone, address, salary, starting_date, department) -> None:
        self.tips_earning = 0
        super().__init__(name, email, phone, address, salary, starting_date, department)
    def take_order(self, order):
        pass
    def transfer_order(self, order):
        pass
    def serve_food(self, order):
        pass
    def receive_tips(self, amount):
        self.tips_earning+=amount

class Manager(Employee):
    def __init__(self, name, email, phone, address, salary, starting_date, department) -> None:
        super().__init__(name, email, phone, address, salary, starting_date, department)

class Food:
    def __init__(self, name, price) -> None:
        self.name=name
        self.price=price
        self.cooking_time=15

class Burger(Food):
    def __init__(self, name, price, meat, ingredients) -> None:
        super().__init__(name, price)
        self.meat=meat
        self.ingredients=ingredients

class Pizza(Food):
    def __init__(self, name, price, size, toppings) -> None:
        super().__init__(name, price)
        self.size=size
        self.toppings=toppings

class Drinks(Food):
    def __init__(self, name, price, isCold =True) -> None:
        super().__init__(name, price)
        self.isCold=isCold

class Menu:
    def __init__(self) -> None:
        self.pizzas=[]
        self.burgers=[]
        self.drinks=[]
    def add_menu_item(self, item_type, item):
        if item_type == 'pizza':
            self.pizzas.append(item)
        elif item_type == "burger":
            self.burgers.append(item)
        elif item_type == "drinks":
            self.drinks.append(item)
    def remove_pizza(self, pizza):
        if pizza in self.pizzas:
            self.pizzas.remove(pizza)
    def show_menu(self):
        for pizza in self.pizzas:
            print(f'name: {pizza.name} price: {pizza.price}')
        for burger in self.burgers:
            print(f'name: {burger.name} price: {burger.price}')
        for drink in self.drinks:
            print(f'name: {drink.name} price: {drink.price}')