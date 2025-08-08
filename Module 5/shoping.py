class Shopping:
    def __init__(self,name):
        self.name=name
        self.cart=[]
    def add_to_cart(self,item,price,quantity):
        product={"item":item,"price":price,"quantity":quantity}
        self.cart.append(product)
    def remove_from_cart(self,item,price,quantity):
        product={"item":item,"price":price,"quantity":quantity}
        self.cart.remove(product)
    def remove_from_cart_2(self,item):
        for i in self.cart:
            if i.get('item')==item:
                self.cart.remove(i)
    def checkout(self,amount):
        total = 0
        for item in self.cart:
            total+=total['price']*item['quantity']
        if amount<total:
            print(f"Please give {total-amount} more")
        elif amount>total:
            print(f"Here is your item and extra money {amount-total}")
        else:
            print(f"Here is your item")


my = Shopping("jahed")
my.add_to_cart("potato",20,"1kg")
my.add_to_cart("mango",300,"1kg")
my.remove_from_cart_2("mango")
print(my.cart)