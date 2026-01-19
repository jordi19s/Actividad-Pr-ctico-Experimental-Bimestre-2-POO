from auto import Auto
from moto import Motocicleta

def main():
    vehiculos = [
        Auto("Honda", "Civic"),
        Motocicleta("Pulsar", "NS200")
    ]

    for v in vehiculos:
        print(v.mostrar_descripcion())

if __name__ == "__main__":
    main()
    