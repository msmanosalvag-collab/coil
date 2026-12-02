from datetime import date


class Reporte:
    def __init__(self, calle, descripcion):
        self.calle = calle              # Calle reportada
        self.descripcion = descripcion  # str
        self.fecha = str(date.today())  # str
        self.activo = False             # bool

    def registrar(self):
        self.activo = True
        print("[REPORTE REGISTRADO] " + self.fecha + " - " + self.calle.nombre + ": " + self.descripcion)

    def finalizar(self):
        self.activo = False
        print("[REPORTE FINALIZADO] " + self.calle.nombre + ": " + self.descripcion)
