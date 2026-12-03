import unittest

from ejercicios import (
    Camion,
    Carro,
    Correo,
    Estudiante,
    Fraccion,
    Inventario,
    Moto,
    Notificador,
    ProductoExento,
    ProductoGeneral,
    SMS,
    Whatsapp,
)


class EjerciciosTest(unittest.TestCase):
    def test_estudiante_promedio_y_validacion(self):
        estudiante = Estudiante("Ana", [3, 4, 5])
        self.assertEqual(estudiante.promedio(), 4)

        with self.assertRaises(ValueError):
            estudiante.agregar_nota(6)

        with self.assertRaises(ValueError):
            estudiante.agregar_nota(-1)

    def test_costos_de_peaje(self):
        vehiculos = [Carro("Sedán"), Moto("Deportivo"), Camion("Carga", 3)]
        costos = [vehiculo.costo_peaje() for vehiculo in vehiculos]
        self.assertEqual(costos, [8000, 4000, 24000])

    def test_fracciones_y_operadores(self):
        mitad = Fraccion(1, 2)
        tercio = Fraccion(2, 6)

        self.assertEqual(mitad + tercio, Fraccion(5, 6))
        self.assertEqual(mitad - tercio, Fraccion(1, 6))
        self.assertEqual(mitad * tercio, Fraccion(1, 6))
        self.assertEqual(str(tercio), "1/3")

        with self.assertRaises(ZeroDivisionError):
            Fraccion(1, 0)

    def test_inventario_y_stock_bajo(self):
        cuaderno = ProductoGeneral("Cuaderno", 5000)
        cuaderno.establecer_stock(20)
        libro = ProductoExento("Libro", 40000)
        libro.establecer_stock(3)

        inventario = Inventario()
        inventario.agregar(cuaderno)
        inventario.agregar(libro)

        self.assertEqual(inventario.vender("Cuaderno", 3), 17850)
        self.assertEqual(len(inventario), 2)
        self.assertEqual(
            [producto.nombre for producto in inventario.productos_stock_bajo()],
            ["Libro"],
        )

    def test_notificador_con_composicion(self):
        notificador = Notificador([Correo(), SMS(), Whatsapp()])
        resultados = notificador.enviar("usuario@example.com", "Hola")

        self.assertEqual(len(resultados), 3)
        self.assertIn("Correo enviado", resultados[0])
        self.assertIn("SMS enviado", resultados[1])
        self.assertIn("WhatsApp enviado", resultados[2])


if __name__ == "__main__":
    unittest.main()
