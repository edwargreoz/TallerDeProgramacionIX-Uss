try:
    print(1/0)
except ZeroDivisionError:
    print("No puedes dividir el valor entre Zero (0)")
except:
    print("Algo mas salio mal")

#La cláusula try con else

try:
    result = 1/3
except ZeroDivisionError as err:
    print(err)
else:
    print(f"Your answer is {result}")

#Ejemplo de IndexError con else
x = [5,8,9,13]
def find_nth_value(x,n):
    try:
        result = x[n]
    except IndexError as err:
        print(err)
    else:
        print("Your answer is ", result)
        
find_nth_value(x,6)
find_nth_value(x,2)
