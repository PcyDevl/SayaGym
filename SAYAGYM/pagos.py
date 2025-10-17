from datetime import datetime

PAGOS_FILE = "pagos.txt"
MIEMBROS_FILE = "miembros.txt"

def cargar_pagos():
    pagos = {}
    try:
        with open(PAGOS_FILE, "r") as f:
            for line in f:
                datos = line.strip().split(", ")
                miembro_id = int(datos[0])  
                pagos[miembro_id] = {"monto": float(datos[1]), "fecha": datos[2]}
    except FileNotFoundError:
        pass  
    return pagos

def cargar_miembros():
    miembros = {}
    try:
        with open(MIEMBROS_FILE, "r") as f:
            for line in f:
                datos = line.strip().split(", ")
                miembro_id = int(datos[0])  
                miembros[miembro_id] = {
                    "nombre": datos[1],
                    "deuda": float(datos[2]),
                    "dni": datos[3],
                    "ruc": datos[4] if len(datos) > 4 else None
                }
    except FileNotFoundError:
        pass  
    return miembros

def guardar_pagos(pagos):
    with open(PAGOS_FILE, "w") as f:
        for miembro_id, pago in pagos.items():
            f.write(f"{miembro_id}, {pago['monto']}, {pago['fecha']}\n")

def registrar_pago(nombre, monto):
    pagos = cargar_pagos()
    miembros = cargar_miembros()

    miembro_encontrado = None
    for miembro_id, miembro in miembros.items():
        if miembro['nombre'].lower() == nombre.lower():
            miembro_encontrado = miembro
            break
    
    if miembro_encontrado:
        miembro_id = miembro_encontrado
        deuda = miembro_id['deuda']
        nuevo_pago = deuda - monto
        miembro_id['deuda'] = max(nuevo_pago, 0)
        
        pagos[miembro_id] = {"monto": monto, "fecha": str(datetime.now())}
        guardar_pagos(pagos)
        
        print(f"Pago registrado. Deuda restante: S/.{miembro_id['deuda']}")
    else:
        print("Miembro no encontrado.")
    
    return miembro_encontrado

def generar_boleta(nombre, dni, monto):
    boleta = f"""
    BOLETA DE PAGO
    Fecha: {datetime.now()}
    NOMBRE: {nombre}
    DNI: {dni}
    Monto: S/.{monto}
    """
    print(boleta)
    with open("boletas.txt", "a") as f:
        f.write(boleta + "\n")
    print("Boleta guardada.")

def generar_factura(dni, monto, ruc):
    factura = f"""
    FACTURA DE PAGO
    Fecha: {datetime.now()}
    DNI: {dni}
    RUC: {ruc}
    Monto: S/.{monto}
    """
    print(factura)
    with open("facturas.txt", "a") as f:
        f.write(factura + "\n")
    print("Factura guardada.")

def procesar_pago(nombre, monto):
    tipo_pago = input("Seleccione tipo de pago (Boleta/Factura): ").lower()

    while True:
        dni = input("DNI: ")
        if dni.isdigit() and len(dni) == 8:
            break
        print("ERROR, solo se admiten 8 números.")

    if tipo_pago == "boleta":
        generar_boleta(nombre, dni, monto)
        print("Pago procesado con éxito.")
        return True

    elif tipo_pago == "factura":
        while True:
            ruc = input("RUC: ")
            if ruc.isdigit() and len(ruc) == 11: 
                break
            print("ERROR, solo se admiten 11 números.")
        generar_factura(dni, monto, ruc)
        print("Pago procesado con éxito.")

    else:
        print("ERROR: Opción no válida. Por favor seleccione 'Boleta' o 'Factura'.")
        return False