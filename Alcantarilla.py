class Alcantarilla:
    def __init__(self, codigo, calle):
        self.codigo = codigo            # str
        self.calle = calle              # Calle a la que pertenece
        self.tapada = False             # bool

    def reportar_tapada(self):
        self.tapada = True

    def limpiar(self):
        self.tapada = False

    def mostrar_estado(self):
        estado = "TAPADA" if self.tapada else "libre"
        print(f"   - Alcantarilla {self.codigo}: {estado}")

