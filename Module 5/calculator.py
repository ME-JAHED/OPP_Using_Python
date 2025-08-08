class Calculator:
    brand = "Casio"
    model = "MS-99"

    def add(self,num1,num2):
        total=num1+num2
        return total
    def deduct(self,num1,num2):
        total=f"totel number was : {num1+num2}" 
        return total
    def multiply(self,num1,num2):
        total = num1*num2
        return total

my_calculator=Calculator()
result = my_calculator.add(1000,2000)
result2 = my_calculator.deduct(500,250)
result3 = my_calculator.multiply(50,2)
print(result)
print(result2)
print(result3)
