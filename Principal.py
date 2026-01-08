from Factura import Factura
from LineaFactura import LineaFactura

F1 = Factura(1, "31-12-2025")
F2 = Factura(2, "01-01-2026")

linea1 = LineaFactura(10, 50, "Factura de la luz")
linea2 = LineaFactura(5, 25, "Factura del agua")
linea3 = LineaFactura(20, 200, "Seguro del coche")
linea4 = LineaFactura(10, 40, "Factura de la luz")
linea5 = LineaFactura(5, 40, "Factura del agua")
linea6 = LineaFactura(20, 350, "Seguro del coche")

F1.crearLinea(linea1)
F1.crearLinea(linea2)
F1.crearLinea(linea3)
F2.crearLinea(linea4)
F2.crearLinea(linea5)
F2.crearLinea(linea6)

F1.mostrarFactura()
F2.mostrarFactura()