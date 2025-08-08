class phone:
    price = 120000
    color = "RED"
    brand ="Apple"
    features = ['camera','speaker','disply']

    def call(self):
        print("call someone i don't know")

    def send_sms(self,sms):
        text=f"sending sms : {sms}"
        return text

my_phone = phone()
my_phone.call()
result = my_phone.send_sms('I miss you')
print(result)