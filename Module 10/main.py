from restaurant import Pizza, Burger, Drinks, Menu
from restaurant import Restaurant, Chef, Server, Manager, Customer
from order import Order
def main():
    menu=Menu()
    pizza_1=Pizza("lal pizza",600,'large',['hot','onion'])
    menu.add_menu_item("pizza", pizza_1)
    pizza_2=Pizza('green pizza', 400, 'medium', ['geen', 'onion'])
    menu.add_menu_item("pizza", pizza_2)
    pizza_3=Pizza('banana pizza', 400, 'medium', ['banana', 'milk'])
    menu.add_menu_item("pizza", pizza_3)


    burger_1=Burger('hot burger', 1000, 'beaf', ['tomato', 'onion'])
    menu.add_menu_item('burger', burger_1)
    burger_2=Burger('chicken burger', 1000, 'chicken', ['tomato', 'onion'])
    menu.add_menu_item('burger', burger_2)
    burger_3=Burger('vage burger', 1000, 'vagetable', ['tomato', 'onion'])
    menu.add_menu_item('burger', burger_3)


    coke=Drinks('coke', 40, True)
    menu.add_menu_item('drinks', coke)
    coffee=Drinks('coffee', 80, False)
    menu.add_menu_item('drinks', coffee)

    menu.show_menu()


    restaurant=Restaurant('shahe baba', 2000, menu)

    chaf=Chef('mylo', 'mylo@gmail.com', '123', 'toto', 1000, 'jan 1,2020', 'chef', 'any')
    restaurant.add_employee('chef', chaf)

    manager=Manager('lal babu', 'lal.babu@gmail.com', '134', 'lalpur', 1500, 'jan 1,2020', 'core')
    restaurant.add_employee('manager', manager)

    server=Server('server', 'nai', '122', 'lalaland', 200, '1 jun,2020', 'server')
    restaurant.add_employee("server", server)

    restaurant.show_employees()


    customer_1=Customer('sakib', 'sakib@gmali.com', 222, 'suklapur', 2000)
    order_1=Order(customer_1, [pizza_1, coke])
    customer_1.place_order(order_1)
    restaurant.add_order(order_1)
    restaurant.receive_payment(order_1, 2000, customer_1)

    print(restaurant.revenue, restaurant.balance)

# call the main 
if __name__ == "__main__":
    main()