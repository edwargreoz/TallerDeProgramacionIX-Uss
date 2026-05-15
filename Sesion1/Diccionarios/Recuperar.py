#Acceso a los elementos de un diccionario


person = {"name": "Jessa", "country": "USA", "telephone": 1178}

print(person["name"])
#salida Jessa
print(person.get("telephone"))
#salida 1178


#Obtener todas las claves y valores

person = {"name": "Jessa", "country": "USA", "telephone": 1178}

print(person.keys())
#salida dict_keys(['name', 'country', 'telephone'])
print(type(person.keys()))
#salida <class 'dict_keys'>

print(person.values())
#salida dict_values(['Jessa', 'USA', 1178])

print(type(person.values()))
#salida <class 'dict_values'>

print(person.items())
#salida dict_items([('name', 'Jessa'), ('country', 'USA'), ('telephone', 1178)])

print(type(person.items()))
#salida <class 'dict_items'>
