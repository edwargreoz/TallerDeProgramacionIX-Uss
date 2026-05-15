#Crear un diccionario con {}

person = {"Nombre":"Jesica","Continete":"USA", "Telefono":929129}
print(person)
#salida {'Nombre': 'Jesica', 'Continete': 'USA', 'Telefono': 929129}

#Crear un diccionario con dict()

person = dict({"Nombre":"Edwar", "Continente":"Peru", "Telefono":942123123})
print(person)
#salida {'Nombre': 'Edwar', 'Continente': 'Peru', 'Telefono': 942123123}

#Crear un diccionarion donde cada elemento es un par

person = dict([("Nombre","Carol"),("Continete","Peru"),("Telefono",929191929)])
print(person)
#salida {'Nombre': 'Carol', 'Continete': 'Peru', 'Telefono': 929191929}

# crear diccionario con claves mixtas claves
# La primera clave es una cadena de texto y la segunda es un número entero.

simple_dict = {"nombre":"Jesus",10:"movil"}

print(simple_dict)
#salida {'nombre': 'Jesus', 10: 'movil'}

# crear diccionario con el valor como una lista

person = {"nombre":"Edwar", "Notas":[12,20,12,12]}
print(person)
#salida{'nombre': 'Edwar', 'Notas': [12, 20, 12, 12]}

#DICCIONARIO VACIO
emptydict = {}

print(type(emptydict))
#salida <class 'dict'>



