class Inventario:
    def __init__ (self):
        self.productos = {}

    def agregar_producto(self, codigo, precio):
        if codigo not in self.productos:
            self.productos[codigo] = precio

    def mostrar_productos(self):
        for codigo in self.productos:
            print(f"{codigo} ${self.productos[codigo]}")

    def consultar_precio(self, codigo):
        if codigo not in self.productos:
            print(f"{codigo} ${self.productos[codigo]}")

mi_tienda = Inventario()
mi_tienda.agregar_producto("coca", 15.50)
mi_tienda.agregar_producto("cheetos", 18.00)
mi_tienda.agregar_producto("Caguama", 48.00)
mi_tienda.mostrar_productos()
mi_tienda.consultar_precio("cheetos")
