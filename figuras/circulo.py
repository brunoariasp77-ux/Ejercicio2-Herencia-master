from figuras.figuraa import Figura

class Circulo(Figura):
    def __init__(self):
        super().__init__()
        self.radio = 0
        self.area = 0

    def leerDatosCirculo(self):
        self.radio = float(input("Radio: "))

    def calcularArea(self):
        self.area = 3.1416 * (self.radio ** 2)
        
    def mostrarDatosCirculo(self):
        print("Radio:", self.radio)
        print("Area:", self.area)