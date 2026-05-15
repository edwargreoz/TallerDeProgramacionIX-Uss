
#basico
def calcular_tarifca(peso, tipo_servicio):
    tarifas = {"ESTANDAR":5.0, "EXPRESS":15.0}
    return tarifas[tipo_servicio] + (peso * 2.5)

#Profesional

def calcular_tarifa(peso: float, tipo_servicio:str) -> float:
    """Calcular la tarifa de una encomiendas:
    Args:
        peso: Peso en kilogramos
        tipo_servicio_ "Estandar". "EXPRESS" O "ECONOMICO"
    return:
        Tarifa en Soles(S/.)"""
    tarifas = {"Estandar":5.0,"Express":15.0,"Economico":3.0}
    base = tarifas.get(tipo_servicio, 5.0)
    return base + (peso * 2.5)
#Llamamos
tarifa = calcular_tarifa(2.5,"Express") 

print(tarifa)
#salida 