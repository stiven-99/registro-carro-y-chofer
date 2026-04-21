import datetime

class Carro:
    def __init__(self, placa, modelo, color):
        self.placa = placa
        self.modelo = modelo
        self.color = color
        self.fecha_entrada = datetime.datetime.now()
        self.fecha_salida = None
        self.chofer = None

    def asignar_conductor(self, chofer_obj):
        self.chofer = chofer_obj

    def registrar_salida(self):
        self.fecha_salida = datetime.datetime.now()

    def __str__(self):

        fecha_e = self.fecha_entrada.strftime("%d/%m/%Y %H:%M")

        if self.fecha_salida:
            fecha_s = self.fecha_salida.strftime("%d/%m/%Y %H:%M")
        else:
            fecha_s = "No ha salido."

        if self.chofer:
            nombre_c = self.chofer.nombre
        else:
            nombre_c = "No hay chofer asignado"

        mensaje = "PLACA: " + self.placa + " | "
        mensaje += "MODELO: " + self.modelo + " | "
        mensaje += "CHOFER: " + nombre_c + " | "
        mensaje += "ENTRADA: " + fecha_e + " | "
        mensaje += "SALIDA: " + fecha_s
        return mensaje