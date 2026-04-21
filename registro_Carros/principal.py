
from base_datos import Sistema_registro


def ejecutar_programa():

    sisreg = Sistema_registro()

    while True:
        print("\n--- CONTROL DE ACCESO ---")
        print("1. Entrada de Carro")
        print("2. Asignar Chofer")
        print("3. Registrar Salida")
        print("4. Consultar (Placa/Chofer)")
        print("5. Ver Todo")
        print("6. Salir")

        op = input("Seleccione: ")
        if op == "1":
            sisreg.registrar_entrada()
        elif op == "2":
            sisreg.registrar_chofer()
        elif op == "3":
            sisreg.registrar_salida()
        elif op == "4":
            sisreg.consultar_registro()
        elif op == "5":
            sisreg.mostrar_todo()
        elif op == "6":
            break


if __name__ == "__main__":
    ejecutar_programa()