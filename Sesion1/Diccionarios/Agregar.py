#Añadiendo elementos al diccionario

person = {"name": "Jessa", 'country': "USA", "telephone": 1178}
person["weight"] = 50

person.update({"height":6})

print(person)

#salida {'name': 'Jessa', 'country': 'USA', 'telephone': 1178, 'weight': 50, 'height': 6}

person = {"name": "Jessa", 'country': "USA"}
# Agregar 2 claves nuevas a la vez
# Pasar las claves nuevas como diccionario

person.update({"weight":50, "height":6})
print(person)

#salida {'name': 'Jessa', 'country': 'USA', 'weight': 50, 'height': 6}

# pasar las nuevas claves como una lista de tuplas

person.update({("city","Texas"),("company","Google",)})
print(person)
#salida {'name': 'Jessa', 'country': 'USA', 'weight': 50, 'height': 6, 'city': 'Texas', 'company': 'Google'}