#Iteración de un diccionario

person = {"name": "Jessa", "country": "USA", "telephone": 1178}

# Iterar el diccionario usando un bucle for
print('key', ':', 'value')
for key in person:
    print(key,":",person[key])

# utilizando el método items()
print("-------------------")

print('key', ':', 'value')
for key_values in person.items():
    print(key_values[0],key_values[1])



