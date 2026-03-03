class Figura:
    def __init__(self):
        self.nombre = ""
        self.color = ""
        
    def leerDatosFigura(self):
        self.nombre = input("Nombre de la figura: ")
        self.color = input("Color de la figura: ")
    def mostrarDatosFigura(self):
        print("Nombre:", self.nombre)
        print("Color:", self.color)
