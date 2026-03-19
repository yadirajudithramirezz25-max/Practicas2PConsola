if __name__ == "__main__":
    from holaMundo import Mensaje
    from operacionesMatematicas import OperacionesMatematicas
    from persona import Persona
    from rectanguloFigura import Rectangulo
    from cuadradoFigura import Cuadrado
    from trianguloEfigura import Triangulo
    print("elige una opcion:")
    print("1. Hola Mundo")
    print("2. Operaciones Matematicas")
    print("3. Persona")
    print("4. FIGURAS GEOMETRICAS")
    opcion = int(input("ingresa el numero de la opcion que deseas: "))
    if opcion == 1:
        mensaje = Mensaje("Hola Mundo programacion con clases")
        mensaje.mostrar()
    elif opcion == 2:
        a = float(input("Ingresa el primer numero: "))
        b = float(input("Ingresa el segundo numero: "))
        operaciones = OperacionesMatematicas()
        print("Suma:", operaciones.sumar(a, b))
        print("Resta:", operaciones.restar(a, b))
        print("Multiplicación:", operaciones.multiplicar(a, b))
        try:
            print("División:", operaciones.dividir(a, b))
        except ValueError as e:
            print(e)
    elif opcion == 3:
        nombre = input("Ingresa tu nombre: ")
        anio_nacimiento = int(input("Ingresa tu año de nacimiento: "))
        anio_actual = int(input("Ingresa el año actual: "))
        
        persona = Persona(nombre, anio_nacimiento)
        edad = persona.calcular_edad(anio_actual)
        
        print(f"{persona.nombre} tiene {edad} años.")
    elif opcion == 4:
        print("Elige una figura geométrica:")
        print("1. Rectángulo")  
        print("2. Cuadrado")
        print("3. Triángulo")
        figura_opcion = int(input("Ingresa el número de la figura que deseas calcular: "))
        if figura_opcion == 1:
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura del rectángulo: "))
            rectangulo = Rectangulo()
            print(f"El área del rectángulo es: {rectangulo.area(base, altura)}")
            print(f"El perímetro del rectángulo es: {rectangulo.perimetro(base, altura)}")
        elif figura_opcion == 2:
            lado = float(input("Ingresa el lado del cuadrado: "))
            cuadrado = Cuadrado()
            print(f"El área del cuadrado es: {cuadrado.area(lado)}")
            print(f"El perímetro del cuadrado es: {cuadrado.perimetro(lado)}")
        elif figura_opcion == 3:
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            triangulo = Triangulo(base, altura)
            print(f"El área del triángulo es: {triangulo.area()}")
    else:
        print("Opción no válida. Por favor, elige una opción válida.")
