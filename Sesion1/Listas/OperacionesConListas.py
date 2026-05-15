#Operaciones con listas

#Ordenar la lista con sort()

mylist = [3, 1, 4,2]
print(mylist)
mylist.sort()
print(mylist)
#salida: [1, 2, 3, 4]

#Invertir una lista usando reverse()

mylist = [3, 1, 4,2]
print(mylist)
mylist.reverse()
print(mylist)
#salida: [2, 4, 1, 3]

#List Comprenhension

inputList = [4,7,11,13,18,20]
squaredList = [var**2 for var in inputList if var%2 == 0]

print(squaredList)
#salida: [16, 324, 400]

even_number = [x for x in range(1,21) if x % 2 == 0]
print(even_number)

#salida [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
even_number = [x for x in range(1,21) if x % 3 == 0]
print(even_number)
#salida [3, 6, 9, 12, 15, 18]

