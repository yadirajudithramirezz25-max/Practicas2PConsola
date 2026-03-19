class Mensaje:
    def __init__(self, texto):
        self.texto = texto 

    def mostrar(self):
        print(self.texto)

if __name__ == "__main__":
    mensaje = Mensaje("Hola Mundo programacion con clases")
    mensaje.mostrar()
