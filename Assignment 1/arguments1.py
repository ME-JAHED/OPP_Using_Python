def elements(*args):
    print(args)
elements('Book','Pen','Computer','Phone')

def name(**kwargs):
   for key,value in kwargs.items():
       print(key,value)
name(first="Fuad",middle="Ali",last="Khan")