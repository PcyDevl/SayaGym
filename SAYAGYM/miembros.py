MIEMBROS_FILE = "miembros.txt"

def cargar_miembros():
    miembros = {}
    try:
        with open(MIEMBROS_FILE, "r") as f:
            for line in f:
                datos = line.strip().split(", ")
                if len(datos) == 5:
                    miembro_id = int(datos[0])
                    miembros[miembro_id] = {
                        "nombre": datos[1],
                        "edad": int(datos[2]),
                        "DNI": datos[3],
                        "tipo_membresia": datos[4].lower(),
                    }
    except FileNotFoundError:
        pass  
    return miembros


def guardar_miembros(membresia):
    with open(MIEMBROS_FILE, "w") as f:
        for miembro_id, miembro in membresia.items():
            f.write(f"{miembro_id}, {miembro['nombre']}, {miembro['edad']}, {miembro['DNI']}, {miembro['tipo_membresia']}\n")


def registrar_miembro():
    miembros = cargar_miembros()

    print("\nRegistro de Miembro")
    while True:
        nombre = input("Nombre Completo: ").strip()
        if all(part.isalpha() for part in nombre.split()):
            break
        else:
            print("El nombre solo debe contener letras. Inténtalo de nuevo.")
    while True:
        edad = input("Edad: ")
        if edad.isdigit():
            edad = int(edad)
            if 10 < edad <= 80:
                break
            else:
                print("La edad debe estar entre 10 y 80. Intentalo nuevamente")
        else:
            print("Por favor, ingresa solo números (positivos).")
    while True:
        dni = input("DNI: ")
        if dni.isdigit() and len(dni) == 8:
            break
        print("ERROR, solo se admiten 8 números.")
    while True:
        tipo_membresia = input("Tipo de Membresía (Mensual/Trimestral/Anual): ").lower()
        if tipo_membresia in ["mensual", "trimestral", "anual"]:
            break
        else:
            print("El tipo de membresía solo debe contener letras. Inténtalo de nuevo.")

    miembro_id = len(miembros) + 1
    miembros[miembro_id] = {
        "nombre": nombre,
        "edad": edad,
        "DNI": dni,
        "tipo_membresia": tipo_membresia,
    }

    guardar_miembros(miembros)
    print(f"Miembro registrado con éxito. ID de miembro: {miembro_id}")


def consultar_miembros():
    miembros = cargar_miembros()

    print("\nListado de Miembros")
    if miembros:
        for miembro_id, miembro in miembros.items():
            print(
                f"ID: {miembro_id} | Nombre: {miembro['nombre']} | DNI: {miembro['DNI']} | Membresía: {miembro['tipo_membresia']} | Edad: {miembro['edad']}"
            )
    else:
        print("No hay miembros registrados.")


def eliminar_miembros():
    miembros = cargar_miembros()

    if not miembros:
        print("\nNo hay miembros registrados.")
        return

    try:
        miembro_id = int(input("Menciona el ID del miembro a eliminar: "))
        if miembro_id in miembros:
            miembro_eliminado = miembros.pop(miembro_id)
            guardar_miembros(miembros)
            print(f"Miembro {miembro_eliminado['nombre']} eliminado con éxito.")
        else:
            print("El ID proporcionado no existe.")
    except ValueError:
        print("ID no válido. Inténtelo de nuevo.")
