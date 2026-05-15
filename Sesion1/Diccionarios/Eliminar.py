#Eliminar elementos del diccionario
person = {'name': 'Jessa', 'country': 'USA', 'telephone': 1178, 'weight': 50, 'height': 6}

deleted_item = person.popitem()

print(deleted_item)
#salida ('height', 6)

#diccionario actualizado
print(person)
#salida {'name': 'Jessa', 'country': 'USA', 'telephone': 1178, 'weight': 50}

deleted_item = person.pop('telephone')
print(deleted_item)
#salida 1178
print(person)
#salida {'name': 'Jessa', 'country': 'USA', 'weight': 50}

del person['weight']
print(person)
#salida {'name': 'Jessa', 'country': 'USA'}

person.clear()

print(person)
#salida {}

#Eliminar diccionario
del person


