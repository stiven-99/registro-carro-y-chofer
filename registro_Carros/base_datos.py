from carro import Carro
from chofer import Chofer


class Sistema_registro:

    def __init__(self):
        self.lista_carros = []

    def registrar_entrada(self):
        print("\n--- NUEVO REGISTRO ---")
        placa = input("Placa: ")
        modelo = input("Modelo: ")
        color = input("Color: ")

        carro_n = Carro(placa, modelo, color)
        self.lista_carros.append(carro_n)

    def registrar_chofer(self):
        print("\n--- 2. ASIGNACION DE CHOFER ---")
        placa_busca = input(
            "Ingrese la placa del carro para asignarle chofer: ")
        carro_encontrado = None

        for carro in self.lista_carros:
            if carro.placa == placa_busca:
                carro_encontrado = carro
                break

        if carro_encontrado:
            nombre = input("Nombre Chofer: ")
            documentoid = input("Documento: ")
            licencia = input("Licencia: ")

            chofer_n = Chofer(nombre, documentoid, licencia)
            carro_encontrado.asignar_conductor(chofer_n)
            print(f"Chofer {nombre} asignado al carro {placa_busca}.")
        else:
            print("No se encontro un carro con esa placa.")

    def registrar_salida(self):
        buscar_placa = input("\nIngrese placa para salida: ")
        encontrado = False

        for carro in self.lista_carros:
            if carro.placa == buscar_placa and carro.fecha_salida is None:
                carro.registrar_salida()
                print(f"Salida registrada para {buscar_placa}")
                encontrado = True
                break
        if not encontrado:
            print("No se encontro el carro o ya salio.")

    def consultar_registro(self):
        print("\n--- CONSULTAR REGISTROS ---")
        print("1. Buscar por Placa")
        print("2. Buscar por Nombre de Chofer")
        sub_opcion = input("Seleccione: ")

        encontrados = []

        busqueda = input("Ingrese el texto a buscar: ")

        for carro in self.lista_carros:
            if sub_opcion == "1":
                if busqueda in carro.placa:
                    encontrados.append(carro)
            elif sub_opcion == "2":
                if carro.chofer and busqueda in carro.chofer.nombre.upper():
                    encontrados.append(carro)

        if encontrados:
            print("\n" + "="*100)
            for e in encontrados:
                print(e)
            print("="*100)
        else:
            print("No se encontraron coincidencias.")

    def mostrar_todo(self):
        print("\n--- HISTORIAL COMPLETO ---")
        if not self.lista_carros:
            print("El historial esta vacio.")
        else:
            for carro in self.lista_carros:
                print(carro)