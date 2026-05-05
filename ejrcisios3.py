from abc import ABC, abstractmethod


class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        pass


class PagoError(Exception):
    pass


class TarjetaCredito(MetodoPago):
    def __init__(self, numero_tarjeta, fecha_expiracion, codigo_seguridad):
        self.numero_tarjeta = self._validar_numero(numero_tarjeta)
        self.fecha_expiracion = self._validar_fecha(fecha_expiracion)
        self.codigo_seguridad = self._validar_codigo(codigo_seguridad)

    def _validar_numero(self, numero):
        tarjeta = str(numero).replace(" ", "")
        if not tarjeta.isdigit() or len(tarjeta) not in (15, 16):
            raise PagoError("Número de tarjeta inválido. Debe tener 15 o 16 dígitos.")
        return tarjeta

    def _validar_fecha(self, fecha):
        try:
            mes, anio = fecha.split("/")
            mes = int(mes)
            anio = int(anio)
        except ValueError:
            raise PagoError("Fecha de expiración inválida. Formato esperado MM/AA.")
        if not 1 <= mes <= 12:
            raise PagoError("Mes de expiración inválido.")
        return f"{mes:02d}/{anio:02d}"

    def _validar_codigo(self, codigo):
        codigo_str = str(codigo)
        if not codigo_str.isdigit() or len(codigo_str) not in (3, 4):
            raise PagoError("Código de seguridad inválido. Debe tener 3 o 4 dígitos.")
        return codigo_str

    def procesar_pago(self, monto):
        if monto <= 0:
            raise PagoError("El monto debe ser mayor que cero.")
        # Simular validación de tarjeta
        if self.numero_tarjeta.startswith("0000"):
            raise PagoError("Tarjeta no válida: número de tarjeta inválido.")
        return f"Pago por ${monto:.2f} procesado con tarjeta de crédito {self.numero_tarjeta[-4:]:>4}."


class Paypal(MetodoPago):
    def __init__(self, correo_electronico, saldo):
        self.correo_electronico = self._validar_correo(correo_electronico)
        self.saldo = self._validar_saldo(saldo)

    def _validar_correo(self, correo):
        if "@" not in correo or "." not in correo:
            raise PagoError("Correo electrónico de PayPal inválido.")
        return correo

    def _validar_saldo(self, saldo):
        try:
            saldo = float(saldo)
        except ValueError:
            raise PagoError("Saldo de PayPal inválido.")
        if saldo < 0:
            raise PagoError("El saldo no puede ser negativo.")
        return saldo

    def procesar_pago(self, monto):
        if monto <= 0:
            raise PagoError("El monto debe ser mayor que cero.")
        if monto > self.saldo:
            raise PagoError("Saldo insuficiente en la cuenta PayPal.")
        self.saldo -= monto
        return f"Pago por ${monto:.2f} procesado con PayPal ({self.correo_electronico}). Saldo restante: ${self.saldo:.2f}."


def menu():
    while True:
        print("\n" + "=" * 50)
        print("               SISTEMA DE PAGO")
        print("=" * 50)
        print("1. Pagar con Tarjeta de Crédito")
        print("2. Pagar con PayPal")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                numero = input("Número de tarjeta (15 o 16 dígitos): ")
                expiracion = input("Fecha de expiración (MM/AA): ")
                codigo = input("Código de seguridad (CVV): ")
                monto = float(input("Monto a pagar: "))
                tarjeta = TarjetaCredito(numero, expiracion, codigo)
                resultado = tarjeta.procesar_pago(monto)
                print(f"\n{resultado}")
            except PagoError as e:
                print(f"\nError de pago: {e}")
            except ValueError:
                print("\nError: el monto debe ser un número válido.")

        elif opcion == "2":
            try:
                correo = input("Correo electrónico PayPal: ")
                saldo = input("Saldo disponible en PayPal: ")
                monto = float(input("Monto a pagar: "))
                cuenta = Paypal(correo, saldo)
                resultado = cuenta.procesar_pago(monto)
                print(f"\n{resultado}")
            except PagoError as e:
                print(f"\nError de pago: {e}")
            except ValueError:
                print("\nError: el monto debe ser un número válido.")

        elif opcion == "3":
            print("\nSaliendo del sistema de pago. ¡Hasta luego!")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
