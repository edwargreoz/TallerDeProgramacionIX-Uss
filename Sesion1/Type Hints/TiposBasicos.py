#Tipos Básicos
from typing import Optional, List, Dict, Tuple

#Tipos Primitivos
codigo: str = "END-001"
peso: float = 2.5
activo: bool = True
cantidad: int = 10

#Listas tipadas

estados = List[str]= ["PENDIENTE", "EN TRANSITO", "ENTREGADO"]

#DICCIONARIO TIPADOS

tarifa_por_tipo: Dict[str,float] = {
    "ESTANDAR": 5.0,
    "EXPRESS":15.0,
    "ECONOMICO":3.0

}

# Optional: puede ser el tipo indicado o None
telefono: Optional[str] = None # Puede no tener telefono
# Python 3.10+ (sintaxis simplificada)
telefono: str | None = None # Equivalente a Optional[str]
