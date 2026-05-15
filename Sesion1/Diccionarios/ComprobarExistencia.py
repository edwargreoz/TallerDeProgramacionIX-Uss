#Comprobación de la existencia de una clave

person = {'name': 'Jessa', 'country': 'USA', 'telephone': 1178}

key_name = 'country'

if key_name in person.keys():
    print("Country name is: ", person[key_name])
else:
    print("Key no found")

#salida Country name is:  USA


