#atributos de clase: son carecteristicas comunes a todos los objetos de una clase
#se definen dentro de la clase pero fuera de cualquier metodo.
#Se accede a ellos mediante la clase o mediante un objeto de clase
class Perro:
    especie = "canis familiaris" #Atributos de clase

    #constructor de clase
    def __init__(self, nombre, edad):
        # Atributos de instacia: propios de cada objeto
        self.nombre = nombre
        self.edad = edad

        # Esto es un método de instancia, que es una función que pertenece
    # a la clase y que puede acceder a los atributos de instancia y de clase.
    # Siempre se definen con verbos en infinitivo (ar, er, ir)
    def ladrar(self):
        return f"{self.nombre} dice: ¡Guau!"

rex = Perro("Rex", 3)
luna = Perro("Luna", 5)

# Acceso a atributos de clase
print(f"Especie de {rex.nombre}: {rex.especie}")
print(f"Especie de {luna.nombre}: {luna.especie}")

# Acceso a atributos de instancia
print(f"{rex.nombre} tiene {rex.edad} años.")
print(f"{luna.nombre} tiene {luna.edad} años.")

#Llamada a metodos de instancia

print(rex.ladrar())
print(luna.ladrar())


class Animal:
    tipo = "animal"

    def __init__(self, nombre, especie, sonido):
        self.nombre = nombre
        self.especie = especie
        self.sonido = sonido

    def hacer_sonido(self):
        return f"{self.nombre} dice: {self.sonido}"


gato = Animal("Michi", "gato", "¡Miau!")
caballo = Animal("Rodolfo", "Pato", "Cuack")

print(f"\nTipo de elemento: {gato.tipo}")
print(f"{gato.nombre} es un {gato.especie}.")
print(f"{caballo.nombre} es un {caballo.especie}.")
print(gato.hacer_sonido())
print(caballo.hacer_sonido())


class Carro:
    tipo = "vehículo"

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def arrancar(self):
        return f"El {self.marca} {self.modelo} está arrancando."


carro1 = Carro("Honda", "Civic")
carro2 = Carro("Ford", "Mustang")

print(f"\nTipo de vehículo: {carro1.tipo}")
print(carro1.arrancar())
print(carro2.arrancar())