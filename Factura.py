class Factura:
    def __init__(self, id_Factura, fecha):
        self.id_Factura = id_Factura
        self.fecha = fecha
        self.linea = []

    def crearLinea(self, linea):
        self.linea.append(linea)

    def mostrarFactura(self):
        print(f"Factura: {self.id_Factura} - {self.fecha}")

        for l in self.linea:
            print(f"Id: {l.id_Linea} - Precio: {l.precio} - Descripcion: {l.descripcion}")
