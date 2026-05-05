from abc import ABC, abstractmethod


# Clase abstracta Notificacion
class Notificacion(ABC):
    def __init__(self, destino):
        self.destino = destino

    @abstractmethod
    def enviar(self):
        pass


# Subclase EmailNotificacion
class EmailNotificacion(Notificacion):
    def __init__(self, destino, asunto, cuerpo):
        super().__init__(destino)
        self.asunto = asunto
        self.cuerpo = cuerpo

    def enviar(self):
        return (
            f"Enviando email a {self.destino}\n"
            f"Asunto: {self.asunto}\n"
            f"Cuerpo: {self.cuerpo}\n"
            "Email enviado con éxito."
        )


# Subclase SMSNotificacion
class SMSNotificacion(Notificacion):
    MAX_CARACTERES = 160

    def __init__(self, destino, mensaje):
        super().__init__(destino)
        self.mensaje = mensaje

    def enviar(self):
        longitud = len(self.mensaje)
        if longitud > self.MAX_CARACTERES:
            return (
                f"Error: El mensaje supera el límite de {self.MAX_CARACTERES} caracteres. "
                f"Longitud actual: {longitud}."
            )
        return (
            f"Enviando SMS a {self.destino}\n"
            f"Mensaje: {self.mensaje}\n"
            "SMS enviado con éxito."
        )


def menu():
    while True:
        print("\n" + "=" * 40)
        print("         SISTEMA DE NOTIFICACIONES")
        print("=" * 40)
        print("1. Enviar notificación por email")
        print("2. Enviar notificación por SMS")
        print("3. Salir")
        print("-" * 40)

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            destino = input("Ingrese el correo electrónico del destinatario: ")
            asunto = input("Ingrese el asunto del email: ")
            cuerpo = input("Ingrese el cuerpo del email: ")
            email = EmailNotificacion(destino, asunto, cuerpo)
            print("\n" + email.enviar())

        elif opcion == "2":
            destino = input("Ingrese el número de teléfono del destinatario: ")
            mensaje = input("Ingrese el mensaje SMS: ")
            sms = SMSNotificacion(destino, mensaje)
            print("\n" + sms.enviar())

        elif opcion == "3":
            print("\nSaliendo del sistema. ¡Hasta luego!")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
