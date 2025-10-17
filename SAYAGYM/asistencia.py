import datetime
import matplotlib.pyplot as plt
from miembros import cargar_miembros

ASISTENCIAS_FILE = "asistencias.txt"

def registrar_asistencia():
    miembros = cargar_miembros()

    if not miembros:
        print("\nNo hay miembros registrados para registrar asistencia.")
        return

    while True:
        try:
            miembro_id = int(input("Ingresa el ID del miembro para registrar asistencia: "))
            if miembro_id in miembros:
                fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open(ASISTENCIAS_FILE, "a") as f:
                    f.write(f"{miembro_id}, {fecha_actual}\n")
                print(f"Asistencia registrada para el miembro {miembros[miembro_id]['nombre']} en {fecha_actual}.")
                break
            else:
                print("\nEl ID proporcionado no existe. Inténtalo de nuevo.")
        except ValueError:
            print("\nID no válido. Inténtelo de nuevo.")
    return

def consultar_asistencia_grafica():
    miembros = cargar_miembros()
    total_miembros = len(miembros)  # Número total de miembros
    if total_miembros == 0:
        print("\nNo hay miembros suficientes para generar un gráfico.")
        return
    
    fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d")  # Solo comparar la fecha (sin la hora)
    asistencias = set()  # Conjunto para almacenar los IDs de los miembros que asistieron

    try:
        with open(ASISTENCIAS_FILE, "r") as f:
            for line in f:
                datos = line.strip().split(", ")
                miembro_id = int(datos[0])  # Obtener el ID del miembro
                fecha = datos[1]  # Obtener la fecha registrada
                if fecha.startswith(fecha_actual):  # Solo considerar las asistencias de hoy
                    asistencias.add(miembro_id)  # Añadir al conjunto de asistencias
    
    except FileNotFoundError:
        print("\nAún no se han registrado asistencias.")
        return
    
    asistieron = len(asistencias)  # Miembros que asistieron hoy
    no_asistieron = total_miembros - asistieron  # Miembros que no asistieron

    # Definir las etiquetas y los valores para el gráfico circular
    etiquetas = ['Asistieron', 'No asistieron']
    valores = [asistieron, no_asistieron]
    colores = ['#4CAF50', '#F44336']  # Colores verde y rojo

    # Mostrar el gráfico circular
    plt.figure(figsize=(6, 6))
    plt.pie(valores, labels=etiquetas, autopct=lambda p: f"{p:.1f}%\n({int(p * total_miembros / 100)})", colors=colores, startangle=90)
    plt.title(f"Asistencias del día {fecha_actual}")
    plt.show()
