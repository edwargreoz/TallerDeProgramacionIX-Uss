def plus_one(number):
    return number+1

add_one = plus_one

print(add_one(5))
#salida 6

#Definir funciones dentro de otras funciones

def plus_one(number):
    def add_one(number):
        return number+1
    
    result = add_one(number)
    return result


value = plus_one(4)
print(value)
#salida 5

print("-----------------------------")

#Pasar funciones como argumentos a otras funciones

def plus_one(number):
    return number+1

def function_call(function):
    number_to_add = 5
    return function(number_to_add)

value = function_call(plus_one)
print(value)
#salida 6  
    
#Funciones que devuelven otras funciones
def hello_function():
    def say_hi():
        return "Hi"
    
    return say_hi
hello = hello_function()

print(hello())

#salida Hi

print("-----------------------------")

#Funciones internas y cierres

def outer_function(message):
    def inner_function():
        print(f"Message from closure: {message}")
    return inner_function

closure_function = outer_function("Hello, closures!")
closure_function()
#salida Message from closure: Hello, closures!

#Creando un decorador
def simple_decorator(func):
    def wrapper():
        print("Before the function call")
        func()
        print("After the function call")
    return wrapper

@simple_decorator
def greet():
 print("Hello!")
greet()

#salida 
# Before the function call
# Hello!
# After the function call


