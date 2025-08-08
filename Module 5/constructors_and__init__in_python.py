class Phone:
    

    def __init__(self,owner,brand,price):
        self.owner=owner
        self.brand=brand
        self.price=price
    
    def send_sms(self,phone,sms):
        text = f"snding sms to : {phone} {sms}"
        print(text)

my_phone = Phone("Jahed","iphone",128000)
print(my_phone.owner,my_phone.brand,my_phone.price)
my_phone.send_sms(my_phone.brand,"i love my phone")
your_phone = Phone("you","youphone",0)
print(your_phone.owner,your_phone.brand,your_phone.price) 