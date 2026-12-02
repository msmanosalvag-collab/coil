class Calle:
    def __init__(self, nombre, barrio):
        self.nombre = nombre            # str
        self.barrio = barrio            # str
        self.inundada = False           # bool
        self.alcantarillas = []         # lista de Alcantarilla (0..*)

    def agregar_alcantarilla(self, alcantarilla):
        """Relaciona una alcantarilla con esta calle."""
        self.alcantarillas.append(alcantarilla)

    def marcar_inundada(self):
        self.inundada = True

    def marcar_despejada(self):
        self.inundada = False

    def mostrar_estado(self):
        estado = "INUNDADA" if self.inundada else "despejada"
        print(f"Calle {self.nombre} ({self.barrio}): {estado}")
        for alc in self.alcantarillas:
            alc.mostrar_estado()
