from vehiculo import Vehiculo

class Auto(Vehiculo):
    def mostrar_descripcion(self):
        return f"Auto - Marca: {self.marca}, Modelo: {self.modelo}"