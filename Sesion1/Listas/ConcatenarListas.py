#Concatenar listas

#usando operador +

list1 = list([1, 2, 3])
list2 = list([4, 5, 6]) 

list3 = list1 + list2   
print("Usando +:", list3)
#salida [1, 2, 3, 4, 5, 6]

list1.extend(list2)
print("Usando .extend():", list1)
#salida [1, 2, 3, 4, 5, 6]

