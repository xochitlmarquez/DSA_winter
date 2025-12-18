class SistemaVentas:
    def __init__(self):
        self.vendedores = {}

    def agregar_vendedor(self, nombre):
        if nombre not in self.vendedores:
            self.vendedores[nombre] = []

    def registrar_venta(self, nombre, monto):
        if nombre in self.vendedores:
            self.vendedores[nombre].append(monto)
        else:
            print(f"Vendedor con nombre {nombre} no encontrado.")

    def mostrar_ventas(self):
        print("Ventas por Vendedor:")
        for vendedor, ventas in self.vendedores.items():
            print(f"Vendedor: {vendedor}, Ventas: {ventas}")

    def total_vendedor(self, nombre):
        if nombre in self.vendedores:
            total = sum(self.vendedores[nombre])
            print(f"Total de ventas de {nombre} es: {total}")
        else:
            print(f"Vendedor con nombre {nombre} no encontrado.")

    def mejor_vendedor(self):
        mejor_nombre = None
        mejor_total = 0
        for vendedor, ventas in self.vendedores.items():
            total = sum(ventas)
            if total > mejor_total:
                mejor_total = total
                mejor_nombre = vendedor
        if mejor_nombre:
            print(f"El mejor vendedor es {mejor_nombre} con un total de ventas de {mejor_total}.")
        else:
            print("No hay vendedores registrados.")

sistema_ventas = SistemaVentas()
sistema_ventas.agregar_vendedor("Ana Gomez")
sistema_ventas.agregar_vendedor("Luis Martinez")
sistema_ventas.registrar_venta("Ana Gomez", 1500)
sistema_ventas.registrar_venta("Ana Gomez", 2500)
sistema_ventas.registrar_venta("Luis Martinez", 3000)
sistema_ventas.mostrar_ventas()
sistema_ventas.total_vendedor("Ana Gomez")
sistema_ventas.mejor_vendedor()