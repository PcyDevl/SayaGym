INVENTARIO_FILE = "inventario.txt"

def cargar_inventario():
    inventario = {}
    try:
        with open(INVENTARIO_FILE, "r") as f:
            for line in f:
                
                datos = line.strip().split(", ")
                producto_id = int(datos[0])
                inventario[producto_id] = {
                    "nombre": datos[1],
                    "precio": float(datos[2]),
                    "existencias": int(datos[3])
                }
    except FileNotFoundError:
        pass  
    return inventario

def guardar_inventario(inventario):
    with open(INVENTARIO_FILE, "w") as f:
        for producto_id, producto in inventario.items():
            
            f.write(f"{producto_id}, {producto['nombre']}, {producto['precio']}, {producto['existencias']}\n")

def mostrar_productos():
    inventario = cargar_inventario()
    
    print("\nInventario de Productos")
    if inventario:
        for producto_id, producto in inventario.items():
            print(f"ID: {producto_id} | Producto: {producto['nombre']} | Precio: S/.{producto['precio']} | Existencias: {producto['existencias']}")
    else:
        print("No hay productos registrados.")

def gestionar_inventario():
    inventario = cargar_inventario()

    print("\nGestión de Inventario")
    print("1. Agregar Producto")
    print("2. Actualizar Producto")
    print("3. Eliminar Producto")
    print("4. Ver Inventario")
    print("5. Volver al Menú Principal")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == '1':
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio del producto: "))
        existencias = int(input("Cantidad en existencia: "))
        
        producto_id = len(inventario) + 1
        inventario[producto_id] = {
            "nombre": nombre,
            "precio": precio,
            "existencias": existencias
        }
        guardar_inventario(inventario)
        print("Producto agregado con éxito.")
    
    elif opcion == '2':
        mostrar_productos()
        producto_id = int(input("Seleccione el ID del producto a actualizar: "))
        
        if producto_id in inventario:
            nombre = input(f"Nuevo nombre (actual: {inventario[producto_id]['nombre']}): ")
            precio = float(input(f"Nuevo precio (actual: S/.{inventario[producto_id]['precio']}): "))
            existencias = int(input(f"Nueva cantidad en existencia (actual: {inventario[producto_id]['existencias']}): "))
            
            inventario[producto_id].update({
                "nombre": nombre,
                "precio": precio,
                "existencias": existencias
            })
            guardar_inventario(inventario)
            print("Producto actualizado con éxito.")
        else:
            print("Producto no encontrado.")
    
    elif opcion == '3':
        mostrar_productos()
        producto_id = int(input("Seleccione el ID del producto a eliminar: "))
        
        if producto_id in inventario:
            del inventario[producto_id]
            guardar_inventario(inventario)
            print("Producto eliminado con éxito.")
        else:
            print("Producto no encontrado.")
    
    elif opcion == '4':
        mostrar_productos()
    
    elif opcion == '5':
        return
    else:
        print("Opción no válida.")