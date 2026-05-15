#Encontrar un elemento en la lista

my_list = list([2, 4, 6, 8, 10, 12])

print(my_list.index(8))
#salida 3

print(my_list.index(100))
#salida ValueError: 100 no existe en la lista
