#Crear tuples

#usando ()

#Number tuple

number_tuple = (10,20,25,75)
print(number_tuple)
#salida (10, 20, 25.75)

string_tuple = ('Juan', 'Carmelo' , 'Emiliano')
print(string_tuple)
#salida ('Juan', 'Carmelo', 'Emiliano')

sample_tuple = ('juan','peres',0,2,4,[2,3,4])
print(sample_tuple)
#salida  ('juan', 'peres', 0, 2, 4, [2, 3, 4])

sample2_tuple = tuple(('juan','peres',0,2,4,[2,3,4],4,3,2,1))
print(sample2_tuple)
#salida ('juan', 'peres', 0, 2, 4, [2, 3, 4], 4, 3, 2, 1)

#Crear tupla con un unico elemento
#Sin  una coma

single_tuple = ('hello')
print(type(single_tuple))
#salida<class 'str'>
print(single_tuple)
#salida hello

#Con una coma

single2_tuble=('hello',)
print(type(single2_tuble))
#salida <class 'tuple'>
print(single2_tuble)
#salida ('hello',)





