
#Eliminar elementos de una lista

my_list = list([2,4,6,8,10,12])

#remover el elemento numero 6

my_list.remove(6)

#remover el elemento numero 8
my_list.remove(8)

print(my_list)
#salida [2, 4, 10, 12]

#Eliminar el elemento presente en el indice dado
my_list = list([2, 4, 6, 8, 10, 12])

#remover el elemento presente en el indice 2

my_list.pop(2)
print(my_list)
#salida [2, 4, 8, 10, 12]

#Eliminar el elemento sin pensar el numero de indice

my_list.pop()
print(my_list)
#salida [2, 4, 8, 10]

#Eliminar un rango de elementos
my_list = list([2, 4, 6, 8, 10, 12])

#Remover un rango de elementos
#remover del indice 2 al 5

del my_list[1:5]
print(my_list)
#salida [2, 12]
my_list = list([2, 4, 6, 8, 10, 12])

#Remover todos los elementos desde el indice 3
del my_list[3:]
print(my_list)
#salida [2, 4, 6] 

#Eliminar todos los elempentos de la lista
my_list = list([2, 4, 6, 8, 10, 12])
my_list.clear()
print(my_list)
#salida []

#eliminar lista entera
del my_list
