# Ejercicio 2: Sistema de Medición de Temperatura
from abc import ABC, abstractmethod


# Clase abstracta SensorTemperatura
class SensorTemperatura(ABC):
    def __init__(self, temperatura):
        self.temperatura = temperatura

    @abstractmethod
    def obtener_temperatura(self):
        pass


# Subclase SensorCelsius
class SensorCelsius(SensorTemperatura):
    def obtener_temperatura(self):
        return f"{self.temperatura}°C"

    def a_fahrenheit(self):
        fahrenheit = (self.temperatura * 9/5) + 32
        return fahrenheit


# Subclase SensorFahrenheit
class SensorFahrenheit(SensorTemperatura):
    def obtener_temperatura(self):
        return f"{self.temperatura}°F"

    def a_celsius(self):
        celsius = (self.temperatura - 32) * 5/9
        return celsius


# Ejercicio 2: Sistema de Medición de Temperatura
from abc import ABC, abstractmethod


# Clase abstracta SensorTemperatura
class SensorTemperatura(ABC):
    def __init__(self, temperatura):
        self.temperatura = temperatura

    @abstractmethod
    def obtener_temperatura(self):
        pass


# Subclase SensorCelsius
class SensorCelsius(SensorTemperatura):
    def obtener_temperatura(self):
        return f"{self.temperatura}°C"

    def a_fahrenheit(self):
        fahrenheit = (self.temperatura * 9/5) + 32
        return fahrenheit


# Subclase SensorFahrenheit
class SensorFahrenheit(SensorTemperatura):
    def obtener_temperatura(self):
        return f"{self.temperatura}°F"

    def a_celsius(self):
        celsius = (self.temperatura - 32) * 5/9
        return celsius


# Menú interactivo
def menu():
    while True:
        print("\n" + "="*40)
        print("     SISTEMA DE MEDICIÓN DE TEMPERATURA")
        print("="*40)
        print("1. Crear sensor en Celsius")
        print("2. Crear sensor en Fahrenheit")
        print("3. Convertir Celsius a Fahrenheit")
        print("4. Convertir Fahrenheit a Celsius")
        print("5. Salir")
        print("-"*40)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            try:
                temp = float(input("Ingrese temperatura en Celsius: "))
                sensor = SensorCelsius(temp)
                print(f"\n✓ Sensor creado: {sensor.obtener_temperatura()}")
            except ValueError:
                print("\n✗ Error: Ingrese un número válido")
        
        elif opcion == "2":
            try:
                temp = float(input("Ingrese temperatura en Fahrenheit: "))
                sensor = SensorFahrenheit(temp)
                print(f"\n✓ Sensor creado: {sensor.obtener_temperatura()}")
            except ValueError:
                print("\n✗ Error: Ingrese un número válido")
        
        elif opcion == "3":
            try:
                temp = float(input("Ingrese temperatura en Celsius: "))
                sensor = SensorCelsius(temp)
                print(f"\n{temp}°C = {sensor.a_fahrenheit()}°F")
            except ValueError:
                print("\n✗ Error: Ingrese un número válido")
        
        elif opcion == "4":
            try:
                temp = float(input("Ingrese temperatura en Fahrenheit: "))
                sensor = SensorFahrenheit(temp)
                print(f"\n{temp}°F = {sensor.a_celsius():.2f}°C")
            except ValueError:
                print("\n✗ Error: Ingrese un número válido")
        
        elif opcion == "5":
            print("\n¡Hasta luego!")
            break
        
        else:
            print("\n✗ Opción inválida")


if __name__ == "__main__":
    menu() 