class RegistroAlumnos:
    def __init__(self):
        self.alumnos = {}

    def agregar_alumno(self, nombre):
        self.alumnos[nombre] = {}

    def agregar_calificacion(self, nombre, cal):
        if nombre in self.alumnos:
            self.alumnos[nombre].append(cal)
        else:
            print(f'{nombre} no existe')

    def mostrar_registro(self):
        for alumno in self.alumnos:
            print(f"{alumno} :{self.alumnos[alumno]}")
                                        
    def promedio_alumno(self, nombre):
        if nombre in self.alumnos:
            calificaciones = self.alumnos[nombre]
            promedio = sum(calificaciones)/(len(calificaciones))
            print(f'{nombre}, promedio:{promedio} - {calificaciones}')
        else:
            print(f'{nombre} no existe!')

tics_3A = RegistroAlumnos()
tics_3A.agregar_alumno('Juan')
tics_3A.agregar_alumno('Ana')
tics_3A.agregar_calificacion('Juan', 8)
tics_3A.agregar_calificacion('Juan', 9)
tics_3A.agregar_calificacion('Juan', 10)
tics_3A.agregar_calificacion('Ana', 5)
tics_3A.agregar_calificacion('Ana', 10)
tics_3A.agregar_calificacion('Ana', 5)
tics_3A.agregar_calificacion('Ana', 5)
tics_3A.mostrar_registro()
tics_3A.promedio_alumno('Juan')
tics_3A.promedio_alumno('Ana')