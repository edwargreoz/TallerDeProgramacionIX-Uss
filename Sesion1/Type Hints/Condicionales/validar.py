# Ejemplo aplicado: validar el estado de una encomienda
estado = "EN_TRANSITO"
if estado == "REGISTRADA":
    print("La encomienda acaba de registrarse.")
elif estado == "EN_TRANSITO":
    print("La encomienda va en camino.")
elif estado == "EN_AGENCIA_DESTINO":
    print("Ya llego a la ciudad de destino.")
elif estado == "ENTREGADA":
    print("Encomienda entregada exitosamente.")
else:
    print("Estado desconocido o cancelado.")

 

# Ejemplo: validar si una encomienda es valida para envio express

peso_kg = 2.5
tipo_servicio = "EXPRESS"
valor_declarado = 500

# Operadores logicos: and, or, not

if tipo_servicio == "EXPRESS" and peso_kg <= 30:
    print("Puede enviarse como EXPRESS")

if peso_kg > 30 or valor_declarado > 5000:
    print("Requiere aprovacion especial")

if not (estado == "CANCELADA"):
    print("Encomienda activa.")

