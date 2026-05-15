#Modificar elementos de una lista - individualmente

my_list = list([2, 4, 6, 8, 10, 12])
# modify single item
my_list[0] = 20
print(my_list)
#salida [20, 4, 6, 8, 10, 12]
my_list[1:4]= [40,60,80]
print(my_list)
#salida [20, 40, 60, 80, 10, 12]

my_list[3:] = [80,100,120]
print(my_list)
#salida[20, 40, 60, 80, 100, 120]

#----------------------------#