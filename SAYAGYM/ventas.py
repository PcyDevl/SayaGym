from inventario import cargar_inventario, guardar_inventario, mostrar_productos
from miembros import cargar_miembros
from pagos import procesar_pago

def realizar_venta():
    inventario = cargar_inventario()
    miembros = cargar_miembros()

    print("\nModo de Venta")
    print("1. Vender Membresía")
    print("2. Vender Productos")
    print("3. Ver Inventario")
    print("4. Volver al Menú Principal")
    
    opcion = input("Seleccione una opción: ")

    if opcion == '1':
        while True:
            print("\nMembresías disponibles:")
            print("1. Mensual - S/.100")
            print("2. Trimestral - S/.270")
            print("3. Anual - S/.960")
        
            tipo_membresia = input("Seleccione el tipo de membresía (1/2/3): ")
            pago = 0
            if tipo_membresia == '1':
                pago = 100
            elif tipo_membresia == '2':
                pago = 270
            elif tipo_membresia == '3':
                pago = 960
            else:
                print("Opción no válida, Intentalo nuevamente.")
                continue
            break
        nombre = input("Nombre del miembro: ")
        miembro_encontrado = None
        for miembro_id, miembro in miembros.items():
            if miembro['nombre'].lower() == nombre.lower():
                miembro_encontrado = miembro
                break
        
        if miembro_encontrado:
            print(f"Miembro encontrado: {nombre}")
            print(f"Precio de la membresía: S/.{pago}")
            if procesar_pago(nombre, pago):
                print("Pago realizado con éxito.")
            else:
                print("Error al procesar el pago.")
        else:
            print("Miembro no encontrado. Registre al miembro primero.")
    
    elif opcion == '2':
        print("\nProductos disponibles:")
        inventario = cargar_inventario()

        if not inventario:
            print("No hay productos registrados en el inventario.")
        else:
            mostrar_productos()
        
            try:
                producto_id = int(input("Seleccione el ID del producto a vender: "))
                if producto_id in inventario:
                    cantidad = int(input("Cantidad a vender: "))
                    if inventario[producto_id]['existencias'] >= cantidad:
                        precio_total = inventario[producto_id]['precio'] * cantidad
                        print(f"Precio total: S/.{precio_total}")
                        if procesar_pago(None, precio_total):
                            inventario[producto_id]['existencias'] -= cantidad
                            guardar_inventario(inventario)
                            print(f"Venta realizada. Se vendieron {cantidad} unidades de {inventario[producto_id]['nombre']}.")
                        else:
                            print("Error al procesar el pago.")
                    else:
                        print("No hay suficiente stock.")
                else:
                    print("Producto no encontrado.")
            except ValueError:
                print("Por favor ingrese un número válido.")
    
    elif opcion == '3':
        mostrar_productos()
    
    elif opcion == '4':
        return
    else:
        print("Opción no válida.")
