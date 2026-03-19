class Persona:
    def __init__(self, nombre, anio_nacimiento):
        self.nombre = nombre
        self.anio_nacimiento = anio_nacimiento
    #calculamos la edad de la persona
    def calcular_edad(self, anio_actual):
        return anio_actual - self.anio_nacimiento
if __name__ == "__main__":
    nombre = input("Ingresa tu nombre: ")
    anio_nacimiento = int(input("Ingresa tu año de nacimiento: "))
    anio_actual = int(input("Ingresa el año actual: "))
    
    persona = Persona(nombre, anio_nacimiento)
    edad = persona.calcular_edad(anio_actual)
    
    print(f"{persona.nombre} tiene {edad} años.")