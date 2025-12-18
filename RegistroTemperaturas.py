class RegistroTemperaturas:
    def __init__(self):
        self.temperaturas = []

    def agregar_temperatura(self, temperatura):
        self.temperaturas.append(temperatura)

    def mostrar_temperaturas (self):
        no_elementos = len(self.temperaturas)

        for elemento in range(no_elementos):
            print(f" {elemento + 1}: {self.temperaturas[elemento]}")

    def contar_mayores_a(self, valor):
        temp_mayores = 0

        for temperatura in self.temperaturas:
            if temperatura > valor:
                temp_mayores += 1

        return temp_mayores
    

itsoeh_winter = RegistroTemperaturas()
itsoeh_winter.agregar_temperatura(22.5)      
itsoeh_winter.agregar_temperatura(25.0)
itsoeh_winter.agregar_temperatura(19.8)
itsoeh_winter.agregar_temperatura(16.8)
itsoeh_winter.mostrar_temperaturas()
print(itsoeh_winter.contar_mayores_a(1))