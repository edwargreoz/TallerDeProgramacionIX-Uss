#1 Argumentos por defecto

def sumatoria(num1, num2=3 , num3= 5):
    return num1 + num2 + num3

#llamamos a la funcion
print (sumatoria(5))

#llamamos a la funcion ingresando 3 parametros
print (sumatoria(5, 10, 8))


# 2 Argumentos Keyword

def describe_pet(animal_type, pet_name):
    """Displey information about a pet."""

    print(f"\nI have a {animal_type}")
    print(f"my {animal_type}'s name is {pet_name.title()}.")

describe_pet('dog','Duque')

#llamaos la funcion cambiando el orden de los argumentos

describe_pet(pet_name='Oliverio', animal_type='Cat')

# 3 Arguementos Posicionales

def describe_pet(animal_type, pet_name):
    """Displey information about a pet."""

    print(f"\nI have a {animal_type}")
    print(f"my {animal_type}'s name is {pet_name.title()}.")

#llamaos la funcion cambiando el orden de los argumentos

describe_pet('dog','Duque')

# 4 Arguentos posicionales arbitrarios
def add(*b):
    result= 0
    for i in b:
        result = result+i
    return result

print(add(1,2,3,4,5))
#salida 15
print(add(10,20))
#salida 30

# 5 Argumentos arbitrarios de palabra clave arbitrarios

def fn (**a):
    for i in a.items():
        print (i)
fn(numbers=5, color='blue',fruits='appple')

"salida:"
('numbers', 5)
('colors', 'blue')
('fruits', 'apple')

def some_function(**keywords):
    print (type(keywords))
    print (keywords)

some_function(first= 11, second= 22, some = 33)


    





