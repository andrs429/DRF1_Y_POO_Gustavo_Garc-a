"""
Ejercicio grupal de POO - Sistema de parqueadero
Integrantes y roles:
- Estudiante 1: Coordinador
- Estudiante 2: Desarrollador de jerarquia
- Estudiante 3: Desarrollador del parqueadero y verificador
"""

from abc import ABC, abstractmethod
from datetime import datetime
from math import ceil
import re


PATRON_PLACA = r"[A-Z]{3}\d{2}[A-Z0-9]"


def normalizar_placa(placa):
    valor = placa.strip().replace(" ", "").upper()
    if not re.fullmatch(PATRON_PLACA, valor):
        raise ValueError("Placa invalida")
    return valor


class Vehiculo(ABC):
    """Superclase abstracta de todos los vehiculos."""

    def __init__(self, placa, propietario):
        self.propietario = propietario
        self.placa = placa

    @property
    def placa(self):
        return self.__placa

    @placa.setter
    def placa(self, valor):
        if not isinstance(valor, str):
            raise ValueError("Placa invalida")

        valor = valor.strip().replace(" ", "").upper()
        if not re.fullmatch(PATRON_PLACA, valor):
            raise ValueError("Placa invalida")
        self.__placa = valor

    @staticmethod
    def horas_a_cobrar(minutos):
        horas = ceil(minutos / 60)
        return max(1, horas)

    @staticmethod
    def cobro_con_tope(horas, tarifa, tope):
        dias_completos, horas_restantes = divmod(horas, 24)
        cobro = dias_completos * tope
        cobro += min(horas_restantes * tarifa, tope)
        return cobro

    @abstractmethod
    def calcular_cobro(self, horas):
        """Cada subclase define su regla de cobro."""

    def __repr__(self):
        return f"{type(self).__name__}(placa='{self.placa}', propietario='{self.propietario}')"


class Carro(Vehiculo):
    TARIFA_HORA = 4000
    TOPE_DIARIO = 30000

    def calcular_cobro(self, horas):
        return self.cobro_con_tope(horas, self.TARIFA_HORA, self.TOPE_DIARIO)


class Moto(Vehiculo):
    TARIFA_HORA = 2000
    TOPE_DIARIO = 12000

    def calcular_cobro(self, horas):
        return self.cobro_con_tope(horas, self.TARIFA_HORA, self.TOPE_DIARIO)


class Camion(Vehiculo):
    TARIFA_HORA = 8000
    RECARGO_INGRESO = 5000

    def calcular_cobro(self, horas):
        return horas * self.TARIFA_HORA + self.RECARGO_INGRESO


class Parqueadero:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.__capacidad = capacidad
        self.__vehiculos = {}
        self.__recaudo = 0

    @property
    def cupos_disponibles(self):
        return self.__capacidad - len(self.__vehiculos)

    @property
    def recaudo_total(self):
        return self.__recaudo

    @property
    def vehiculos_dentro(self):
        return [vehiculo for vehiculo, ingreso in self.__vehiculos.values()]

    def ingresar(self, vehiculo, ingreso=None):
        ingreso = ingreso or datetime.now()
        placa = vehiculo.placa

        if placa in self.__vehiculos:
            raise ValueError("La placa ya esta dentro")
        if self.cupos_disponibles == 0:
            raise RuntimeError("El parqueadero esta lleno")

        self.__vehiculos[placa] = (vehiculo, ingreso)

    def retirar(self, placa, salida=None):
        salida = salida or datetime.now()
        placa = normalizar_placa(placa)

        if placa not in self.__vehiculos:
            raise KeyError("La placa no esta dentro")

        vehiculo, ingreso = self.__vehiculos[placa]
        if salida < ingreso:
            raise ValueError("La salida es anterior a la entrada")

        diferencia = salida - ingreso
        minutos = diferencia.total_seconds() / 60
        horas = vehiculo.horas_a_cobrar(minutos)
        cobro = vehiculo.calcular_cobro(horas)

        del self.__vehiculos[placa]
        self.__recaudo += cobro
        return cobro


from datetime import datetime


def lanza(excepcion, funcion, *args):
    try:
        funcion(*args)
    except excepcion:
        return True
    return False


base = datetime(2026, 11, 20, 8, 0)


# --- Encapsulamiento y validacion de placa ---
carro = Carro("abc123", "Ana")
assert carro.placa == "ABC123"
assert lanza(ValueError, Carro, "12", "X")
assert lanza(ValueError, Moto, "ABCD12", "X")


# --- Abstraccion ---
assert lanza(TypeError, Vehiculo, "ABC123", "X")


# --- Tiempo a cobrar ---
assert Vehiculo.horas_a_cobrar(0) == 1
assert Vehiculo.horas_a_cobrar(60) == 1
assert Vehiculo.horas_a_cobrar(61) == 2


# --- Polimorfismo: reglas de cobro por tipo ---
assert Moto("AAA11A", "X").calcular_cobro(3) == 6000
assert Moto("AAA11A", "X").calcular_cobro(8) == 12000
assert Moto("AAA11A", "X").calcular_cobro(24) == 12000
assert carro.calcular_cobro(4) == 16000
assert carro.calcular_cobro(30) == 54000
assert Camion("TRK789", "X").calcular_cobro(2) == 21000
assert Camion("TRK789", "X").calcular_cobro(30) == 245000


# --- Parqueadero: flujo completo ---
p = Parqueadero("Central", 3)
moto = Moto("XYZ45A", "Luis")
camion = Camion("TRK789", "Marta")

p.ingresar(carro, base)
p.ingresar(moto, base)
p.ingresar(camion, base)
assert p.cupos_disponibles == 0
assert len(p.vehiculos_dentro) == 3

assert lanza(RuntimeError, p.ingresar, Carro("QWE111", "Pedro"), base)
assert lanza(ValueError, p.ingresar, carro, base)

assert p.retirar("abc123", datetime(2026, 11, 20, 11, 10)) == 16000
assert p.retirar("XYZ45A", datetime(2026, 11, 20, 13, 0)) == 10000
assert lanza(ValueError, p.retirar, "TRK789", datetime(2026, 11, 20, 7, 0))
assert len(p.vehiculos_dentro) == 1
assert p.retirar("TRK789", datetime(2026, 11, 20, 10, 0)) == 21000

assert lanza(KeyError, p.retirar, "ZZZ999")
assert p.recaudo_total == 47000
assert p.cupos_disponibles == 3


# --- Encapsulamiento del parqueadero ---
assert lanza(AttributeError, setattr, p, "recaudo_total", 0)
assert lanza(AttributeError, setattr, p, "cupos_disponibles", 99)

print("Todas las pruebas pasaron")
