from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from math import gcd


class Estudiante:
    def __init__(self, nombre: str, notas: list[float] | None = None):
        self.nombre = nombre
        self._notas: list[float] = []
        for nota in notas or []:
            self.agregar_nota(nota)

    @property
    def notas(self) -> list[float]:
        return self._notas.copy()

    def agregar_nota(self, nota: float) -> None:
        if not isinstance(nota, (int, float)):
            raise TypeError("La nota debe ser numérica")
        if nota < 0 or nota > 5:
            raise ValueError("La nota debe estar entre 0 y 5")
        self._notas.append(float(nota))

    def promedio(self) -> float:
        if not self._notas:
            return 0.0
        return sum(self._notas) / len(self._notas)


class Vehiculo(ABC):
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod
    def costo_peaje(self) -> float:
        """Calcula el costo del peaje para el vehículo."""


class Carro(Vehiculo):
    def costo_peaje(self) -> float:
        return 8000.0


class Moto(Vehiculo):
    def costo_peaje(self) -> float:
        return 4000.0


class Camion(Vehiculo):
    def __init__(self, nombre: str, ejes: int):
        super().__init__(nombre)
        if ejes < 1:
            raise ValueError("El camión debe tener al menos un eje")
        self.ejes = ejes

    def costo_peaje(self) -> float:
        return 8000.0 * self.ejes


class Fraccion:
    def __init__(self, numerador: int, denominador: int):
        if denominador == 0:
            raise ZeroDivisionError("El denominador no puede ser cero")
        if numerador == 0:
            self.numerador = 0
            self.denominador = 1
            return

        divisor = gcd(numerador, denominador)
        if denominador < 0:
            divisor = -divisor
        self.numerador = numerador // divisor
        self.denominador = denominador // divisor

    def __add__(self, otro: "Fraccion") -> "Fraccion":
        return Fraccion(
            self.numerador * otro.denominador + otro.numerador * self.denominador,
            self.denominador * otro.denominador,
        )

    def __sub__(self, otro: "Fraccion") -> "Fraccion":
        return Fraccion(
            self.numerador * otro.denominador - otro.numerador * self.denominador,
            self.denominador * otro.denominador,
        )

    def __mul__(self, otro: "Fraccion") -> "Fraccion":
        return Fraccion(
            self.numerador * otro.numerador,
            self.denominador * otro.denominador,
        )

    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Fraccion):
            return False
        return (
            self.numerador == otro.numerador
            and self.denominador == otro.denominador
        )

    def __str__(self) -> str:
        return f"{self.numerador}/{self.denominador}"

    def __repr__(self) -> str:
        return f"Fraccion({self.numerador}, {self.denominador})"


@dataclass
class Producto(ABC):
    nombre: str
    precio: float
    _stock: int = field(default=0, init=False, repr=False)

    def __post_init__(self) -> None:
        if self.precio < 0:
            raise ValueError("El precio no puede ser negativo")

    @property
    def stock(self) -> int:
        return self._stock

    def establecer_stock(self, cantidad: int) -> None:
        if not isinstance(cantidad, int):
            raise TypeError("La cantidad debe ser entera")
        if cantidad < 0:
            raise ValueError("El stock no puede ser negativo")
        self._stock = cantidad

    def agregar_stock(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self._stock += cantidad

    def retirar_stock(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self._stock:
            raise ValueError(f"Stock insuficiente de {self.nombre}")
        self._stock -= cantidad

    @abstractmethod
    def precio_final(self) -> float:
        """Calcula el precio con impuestos o exenciones."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.nombre!r}, stock={self._stock})"


@dataclass
class ProductoGeneral(Producto):
    def precio_final(self) -> float:
        return self.precio * 1.19


@dataclass
class ProductoExento(Producto):
    def precio_final(self) -> float:
        return self.precio


class Inventario:
    def __init__(self) -> None:
        self._productos: dict[str, Producto] = {}

    def agregar(self, producto: Producto) -> None:
        self._productos[producto.nombre] = producto

    def vender(self, nombre: str, cantidad: int) -> float:
        producto = self._productos[nombre]
        producto.retirar_stock(cantidad)
        return producto.precio_final() * cantidad

    def valor_total(self) -> float:
        return sum(
            producto.precio_final() * producto.stock
            for producto in self._productos.values()
        )

    def productos_stock_bajo(self, umbral: int = 5) -> list[Producto]:
        if umbral < 0:
            raise ValueError("El umbral no puede ser negativo")
        return [
            producto
            for producto in self._productos.values()
            if producto.stock < umbral
        ]

    def __len__(self) -> int:
        return len(self._productos)

    def __iter__(self):
        return iter(self._productos.values())


class Canal(ABC):
    @abstractmethod
    def enviar(self, destinatario: str, mensaje: str) -> str:
        """Envía una notificación por el canal."""


class Correo(Canal):
    def enviar(self, destinatario: str, mensaje: str) -> str:
        return f"Correo enviado a {destinatario}: {mensaje}"


class SMS(Canal):
    def enviar(self, destinatario: str, mensaje: str) -> str:
        return f"SMS enviado a {destinatario}: {mensaje}"


class Whatsapp(Canal):
    def enviar(self, destinatario: str, mensaje: str) -> str:
        return f"WhatsApp enviado a {destinatario}: {mensaje}"


class Notificador:
    def __init__(self, canales: list[Canal] | None = None):
        self._canales = list(canales or [])

    def agregar_canal(self, canal: Canal) -> None:
        self._canales.append(canal)

    def enviar(self, destinatario: str, mensaje: str) -> list[str]:
        return [
            canal.enviar(destinatario, mensaje)
            for canal in self._canales
        ]
