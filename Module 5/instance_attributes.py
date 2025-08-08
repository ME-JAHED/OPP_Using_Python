class Shop:
    shopping_mall = "Jamuna"
    def __init__(self,buyer):
        self.buyer=buyer
        self.cart = []

    def add_to_cart(self,item):
        self.cart.append(item)

jahed = Shop("Jahed")
jahed.add_to_cart("Phone")
print(jahed.cart)

someone = Shop("TIm")
someone.add_to_cart("shart")
print(someone.cart)