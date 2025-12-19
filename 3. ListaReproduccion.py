class ListaReproduccion:
    def __init__(self, nombrelista):
        self.nombrelista = nombrelista 
        self.canciones = [] 

    def agregar_cancion(self, cancion):
        self.canciones.append(cancion)

    def mostrar_canciones(self):
        elementos = len(self.canciones)
        for elemento in range(elementos):
          print(f"{elemento+1}. {self.canciones[elemento]}")

mi_lista = ListaReproduccion("Mi lista de canciones")
mi_lista.agregar_cancion("Karaoke - Gustavo Cerati")
mi_lista.agregar_cancion("Lago en el Cielo - Gustavo Cerati")
mi_lista.agregar_cancion("Cosas imposibles - Gustavo Cerati")
mi_lista.agregar_cancion("En la Ciudad de la Furia - Soda Stereo")
mi_lista.agregar_cancion("Deja vu  - Gustavo Cerati")
mi_lista.agregar_cancion("Ecos - Soda Stereo")
mi_lista.mostrar_canciones()
