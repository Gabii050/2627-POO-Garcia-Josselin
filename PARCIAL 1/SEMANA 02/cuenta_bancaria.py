class CuentaBancaria:

    def __init__(self, titular: str, tipo_cuenta: str, saldo: float = 0.0):
        # Atributos de la clase (3 atributos)
        self.titular = titular
        self.tipo_cuenta = tipo_cuenta
        self.saldo = saldo

    def depositar(self, monto: float) -> None:

        if monto > 0:
            self.saldo += monto
            print(f"[Depósito] {self.titular} depositó ${monto:.2f}. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("[Error] El monto a depositar debe ser mayor que cero.")

    def retirar(self, monto: float) -> None:

        if monto <= 0:
            print("[Error] El monto a retirar debe ser mayor que cero.")
        elif monto > self.saldo:
            print(f"[Error] Fondos insuficientes en la cuenta de {self.titular}. Saldo actual: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f"[Retiro] {self.titular} retiró ${monto:.2f}. Saldo restante: ${self.saldo:.2f}")

    def mostrar_resumen(self) -> None:

        print(f"Titular: {self.titular} | Cuenta: {self.tipo_cuenta} | Saldo: ${self.saldo:.2f}")


if __name__ == "__main__":

    cuenta_josselin = CuentaBancaria("Josselin García", "Ahorros", 250.00)
    cuenta_jostyn = CuentaBancaria("Jostyn Jimènez", "Corriente", 120.00)

    print("===== PRUEBA OBJETO 1 =====")
    cuenta_josselin.mostrar_resumen()
    cuenta_josselin.depositar(100.00)
    cuenta_josselin.retirar(75.00)
    cuenta_josselin.mostrar_resumen()

    print("\n===== PRUEBA OBJETO 2 =====")
    cuenta_jostyn.mostrar_resumen()
    cuenta_jostyn.retirar(200.00)  # Intento de retiro mayor al saldo
    cuenta_jostyn.depositar(80.00)
    cuenta_jostyn.retirar(50.00)
    cuenta_jostyn.mostrar_resumen()