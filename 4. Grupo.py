class Grupo:
    def __init__(self, nombregrupo):
        self.nombregrupo = nombregrupo
        self.calificaciones = []

    def agregar_calificacion (self, calificacion):
        self.calificaciones.append(calificacion)

    def mostrar_calificaciones(self):
        no_elementos = len(self.calificaciones)

        for elemento in range(no_elementos):
            print(f" {elemento + 1}: {self.calificaciones[elemento]}")

    def obtener_calificacion(self, indice):
        print(f" Indice: {indice} Calificacion: {self.calificaciones[indice - 1]}")

grupo1 = Grupo("Tics 3A")
grupo1.agregar_calificacion(8)
grupo1.agregar_calificacion(10)
grupo1.agregar_calificacion(7)
grupo1.agregar_calificacion(6)
grupo1.mostrar_calificaciones()
indice = int(input(" Ingrese el indice de la calificacion que desea obtener: "))
grupo1.obtener_calificacion(indice)