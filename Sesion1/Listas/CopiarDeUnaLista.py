#Copia de una lista

#Usando el operador de asignación =
my_list1 = list([1, 2, 3])

new_list = my_list1

print("Nueva lista:", new_list)
#Realizando cambios en la lista original
my_list1.append(4)

#Imprimir ambas copias
print(my_list1)
#salida [1, 2, 3, 4]
print(new_list)
#salida [1, 2, 3, 4]

#Usando el método copy()
my_list1 = list([1, 2, 3])

new_list = my_list1.copy()
print(new_list)

my_list1.append(4.5)
print(my_list1)
#salida [1, 2, 3, 4.5]

print(new_list)
#salida [1, 2, 3]






