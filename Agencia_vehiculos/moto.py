from vehiculo import Vehiculo

class Motocicleta(Vehiculo):
    def mostrar_descripcion(self):
        return f"Motocicleta - Marca: {self.marca}, Modelo: {self.modelo}"