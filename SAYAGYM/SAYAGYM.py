from miembros import registrar_miembro
from inventario import gestionar_inventario
from ventas import realizar_venta
from pagos import procesar_pago
from miembros import consultar_miembros
from miembros import eliminar_miembros
from asistencia import registrar_asistencia
from asistencia import consultar_asistencia_grafica

# Constantes para mensajes
SAYAGYM = "SAYAGYM"
SISTEMA = "Sistema de Gestión del Gym"
MIEMBROS = "1. Gestión de Miembros"
VENTAS = "2. Ventas"
INVENTARIO = "3. Gestión de Inventario"
PAGOS = "4. Pagos"
ASISTENC = "5. Gestión de Asistencia"
SALIR = "6. Salir"


def menu_principal():
    while True:
        print("")
        print(SAYAGYM.center(210, " "))
        print(SISTEMA.center(210, " "))
        print(MIEMBROS.center(210, " "))
        print(VENTAS.center(210, " "))
        print(INVENTARIO.center(210, " "))
        print(PAGOS.center(210, " "))
        print(ASISTENC.center(210, " "))
        print(SALIR.center(210, " "))

        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            while True:
                print("\nSistema de Gestión del Gym")
                print("\nSistema de Gestión de miembros")
                print("1. Registro de Miembros")
                print("2. Consultar Miembros")
                print("3. Eliminar Miembros")
                print("4. Salir")
                opcion1 = input("Seleccione una opción: ")
                if opcion1 == '1':
                    registrar_miembro()
                elif opcion1 =='2':
                    consultar_miembros()
                elif opcion1 == '3':
                    eliminar_miembros()
                elif opcion1 == '4':
                    break
        elif opcion == '2':
            realizar_venta()
        elif opcion == '3':
            gestionar_inventario()
        elif opcion == '4':
            # Aquí podrías pedir datos antes de llamar a procesar_pago
            nombre = input("Ingrese el nombre del miembro para procesar el pago: ")
            monto = float(input("Ingrese el monto del pago: "))
            procesar_pago(nombre, monto)
        elif opcion == '5':
            print("\nSistema de Gestión del Gym")
            print("\nSistema de Gestión de asistencias")

            while True:
                print("1. Consultar asistencias")
                print("2. Registrar asistencia")
                print("3. Salir")
                opcion2 = input("Seleccione una opción: ")
                
                if opcion2 == '1':
                    consultar_asistencia_grafica()
                elif opcion2 == '2':
                    registrar_asistencia()
                elif opcion2 == '3':
                    print("Saliendo del sistema de asistencias.")
                    break
                else:
                    print("Opción no válida. Intentalo nuevamente.")

        elif opcion == '6':
            print("Saliendo del sistema.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal()
