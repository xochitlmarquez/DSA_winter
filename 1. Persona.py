class Persona: 
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print (f" Hola soy {self.nombre} y tengo {self.edad} años ")
    
    def es_mayor_de_edad(self):
        return self.edad >= 18

persona1 = Persona("Juan Lopez", 25)
persona2 = Persona("Juana Martinez", 17)

persona1.saludar()
persona2.saludar()

print(persona1.es_mayor_de_edad())
print(persona2.es_mayor_de_edad())

