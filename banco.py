# ==============================================================================
# ARCHIVO: banco.py
# Propósito: Contiene la lógica pura del banco (sin interfaz gráfica ni web).
# ==============================================================================

class CuentaBancaria:
    """Representa una cuenta individual y controla sus operaciones."""

    def __init__(self, titular, nip, saldo_inicial=0.0):
        # Atributo público con el nombre del cliente.
        self.titular = titular
        # Atributos privados (__) para proteger el NIP y el dinero.
        self.__nip = nip
        self.__saldo = float(saldo_inicial)
        # Lista que guarda cada movimiento realizado.
        self.historial = []
        self.registrar_movimiento(f"Cuenta abierta con ${self.__saldo:.2f}")

    def verificar_nip(self, nip_ingresado):
        """Devuelve True si el NIP coincide con el guardado, False si no."""
        return self.__nip == nip_ingresado

    def consultar_saldo(self):
        """Devuelve el saldo actual de forma segura."""
        return self.__saldo

    def depositar(self, cantidad):
        """Suma dinero si la cantidad es mayor a cero."""
        if cantidad > 0:
            self.__saldo += cantidad
            self.registrar_movimiento(f"Depósito: +${cantidad:.2f}")
            return True
        return False

    def retirar(self, cantidad):
        """Resta dinero si es positivo y alcanza el saldo actual."""
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            self.registrar_movimiento(f"Retiro: -${cantidad:.2f}")
            return True
        return False

    def registrar_movimiento(self, descripcion):
        """Agrega un texto descriptivo al historial."""
        self.historial.append(descripcion)
