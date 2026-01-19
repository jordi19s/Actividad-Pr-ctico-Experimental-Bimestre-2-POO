class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_descripcion(self):
        raise NotImplementedError("Este método debe ser implementado por la subclase")