# Iterar sobre una lista de encomiendas

Encomiendas = [
    {"codigo": "ENC-001", "peso": 2.5, "estado": "EN_TRANSITO"},
    {"codigo": "ENC-002", "peso": 0.8, "estado": "ENTREGADA"},
    {"codigo": "ENC-003", "peso": 15.0, "estado": "REGISTRADA"},
]

for enc in Encomiendas:
    print(f"Codigo: {enc['codigo']} | Estado: {enc['estado']}")
    
# for con range(): iterar un numero especifico de veces
for i in range(5):
    print(i) # 0, 1, 2, 3, 4
# range(inicio, fin, paso)
for i in range(1, 10, 2):
    print(i) # 1, 3, 5, 7, 9
# for con enumerate(): indice + valor

ciudades = ["Lima", "Arequipa", "Trujillo", "Cusco"]

for indice, ciudad in enumerate(ciudades, start=1):
    print(f"{indice}. {ciudad}")

tarifas = {"ESTANDAR": 5.0, "EXPRESS": 15.0, "ECONOMICO": 3.0}

for tipo, precio in tarifas.items():
    print(f"Tipo {tipo}: S/. {precio:.2f}")