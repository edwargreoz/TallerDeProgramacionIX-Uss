# Simular reintentos de entrega de una encomienda
intentos = 0
max_intentos = 3
entregada = False

while intentos < max_intentos and not entregada:
    intentos += 1
    print(f"Intento {intentos} de entrega...")
 # Simulacion: entrega exitosa en el 2do intento
    if intentos == 2:
        entregada = True
        print("Encomienda entregada exitosamente.")
if not entregada:
    print(f"No se pudo entregar despues de {max_intentos} intentos.")