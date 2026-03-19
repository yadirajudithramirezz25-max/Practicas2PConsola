class OperacionesMatematicas:
    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b != 0:
            return a / b
        else:
            raise ValueError("No se puede dividir por cero")
if __name__ == "__main__":
    operaciones = OperacionesMatematicas()
    a = float(input("Ingresa el primer numero: "))
    b = float(input("Ingresa el segundo numero: "))
    print("Suma:", operaciones.sumar(a, b))
    print("Resta:", operaciones.restar(a, b))
    print("Multiplicación:", operaciones.multiplicar(a, b))
    print("División:", operaciones.dividir(a, b))
