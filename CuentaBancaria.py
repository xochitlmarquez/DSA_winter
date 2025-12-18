class CuentaBancaria:
    def __init__ (self, titular, saldo_inicial): #inicializa el valor de los atributos
        self.titular = titular
        self.saldo_inicial = saldo_inicial

    def mostrar_info(self):
        print(f" titular: {self.titular}, saldo actual: {self.saldo_inicial}")
         
    def depositar(self, cantidad):
        self.saldo_inicial += cantidad
        print(f" Se han depositado: {cantidad}. Saldo actual: {self.saldo_inicial}")

    def retirar(self, cantidad):
        if cantidad > self.saldo_inicial:
            print(" Fondos insuficientes ")
        else:
            self.saldo_inicial -= cantidad
            print(f" Se han retirado: {cantidad}. Saldo actual: {self.saldo_inicial}")

cuenta1 = CuentaBancaria("Juan Ramirez", 1000)
cuenta2 = CuentaBancaria("Michel Gonzales", 1000)

cuenta1.mostrar_info()
cuenta1.depositar(200)
cuenta1.retirar(500)

cuenta2.mostrar_info()
cuenta2.retirar(1200)
cuenta2.depositar(200)
