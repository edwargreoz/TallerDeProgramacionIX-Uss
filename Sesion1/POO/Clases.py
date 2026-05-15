# Analogia: La clase "Encomienda" es el molde
# Cada encomienda especifica (ENC-001, ENC-002...) es un objeto

class Encomiendas:
    #definicion del nuestro constructor
    def __init__(self, codigo:str,peso:float, remitente: str):
        self.codigo = codigo
        self.peso = peso
        self.remitente = remitente
        self.estado = "REGRSITRADA"
    

    def cambiar_estado(self, nuevo_estado:str)->None:
        self.estado = nuevo_estado

        print(f"Encomienda {self.codigo}->{nuevo_estado}")

        pass
    def __str__(self)->str:
        return f"[{self.codigo}] {self.remitente}| Estado: {self,self.estado}"
    
#crer objeto

enc1 = Encomiendas("ECN-001",2.5,'JUAN MARTINES')

enc2 = Encomiendas("ECN-002",0.8 ,'Maria Garcia')

#llamar a metodos

print(enc1.cambiar_estado("EN_TRANSITO"))

print(enc1)


