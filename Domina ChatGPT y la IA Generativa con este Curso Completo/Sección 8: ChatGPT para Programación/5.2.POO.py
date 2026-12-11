#CÓDIGO SIN POO

nombre = "Juan"
edad = 25
saldo = 1000

def depositar(monto):
    global saldo
    saldo += monto
    return saldo

#PEDIRLE A CHARGPT QUE USE POO

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        """Añade dinero a la cuenta."""
        self.saldo += monto
        return self.saldo

    def retirar(self, monto):
        """Resta dinero de la cuenta si hay suficiente saldo."""
        if monto > self.saldo:
            return "Saldo insuficiente"
        self.saldo -= monto
        return self.saldo

# Uso de la clase
cuenta = CuentaBancaria("Juan", 1000)
print("Saldo inicial:", cuenta.saldo)
print("Nuevo saldo tras depósito:", cuenta.depositar(500))
print("Nuevo saldo tras retiro:", cuenta.retirar(300))
