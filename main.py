from figuras.triangulo import Triangulo
from figuras.circulo import Circulo
from figuras.figuraa import Figura

def main():
    fig=Figura()
    fig.leerDatosFigura()
    fig.mostrarDatosFigura()
    print ("\n Circulo")
    cir = Circulo()
    cir.leerDatosFigura()
    cir.leerDatosCirculo()
    cir.calcularArea()
    print ("**************")
    cir.mostrarDatosFigura()
    cir.mostrarDatosCirculo()
    print ("***************")
    tri = Triangulo()
    tri.leerDatosFigura()
    tri.LeerDatosTriangulo()
    tri.calcularArea()
    print ("**************")
    tri.mostrarDatosFigura()
    tri.mostrarDatosTriangulo()
    
if __name__ == "__main__":
    main()
    