#Creando mi primer decorador

def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    
    return wrapper

def say_hi():
    return "hello there"

decorate = uppercase_decorator(say_hi)

print(decorate())
#salida HELLO THERE

#usando el @

@uppercase_decorator
def say_hi():
    return "Buenas mi genteee"

print(say_hi())

