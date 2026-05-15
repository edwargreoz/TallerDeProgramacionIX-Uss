#Modificar los valores de las claves del diccionario

person = {"name": "Jessa", "country": "USA"}

person["country"] = "Canada"

print(person["country"])
#salida Canada

person.update({"country":"USA"})
print(person["country"])
#salida USA
