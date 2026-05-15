#acceder a los elementos de una lista con indexsacion 

lenguajes = ['Python', 'C++', 'JavaScript']

#accediendo al tercer elemento

print("lenguajes[2]:", lenguajes[2])

#accediendo al primer elemento

print("lenguajes[0]:", lenguajes[0])

#Index negativo

my_list = [1,2,3,4, 'Jose', 'Mario',5,4,'Agua']

#accediendo al ultimo elemento

print("Ultimo elemento de my_list[-1]:", my_list[-1])

#accediendo al penultimo elemento

print("El penultimo elemento de my_list[-2]:", my_list[-2])

#accediendo al antepenultimo elemento

print("El antepenultimo elemento de my_list[-3]:", my_list[-3])

#listas slicing

my_list = [0,1,2,3,4,5,6,7,8]
print (my_list[-6:-4])
print(my_list[-9:-3:2])
#Numero impares
print(my_list[-8:-1:2])
#Numero pares
print(my_list[-9:-1:2])

#Iterando una lista
my_list = [2,4,5,6, 'TOM', 'JERRY']

#Interando la lista con un for

for item in my_list:
    print(item)

my_list = [2,4,5,6, 'TOM', 'JERRY',2,4,10]

#Interando la lista con un for

for i in range(0, len(my_list)):
    print(my_list[i])