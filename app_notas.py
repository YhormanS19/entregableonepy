estudiante = {
    "nombre": "Estudiante Prueba",
    "notas": []
}

def registrar_ingreso():
    """Registra o actualiza el nombre del estudiante."""
    print("\n//Registrar Ingreso//")
    nuevo_nombre = input("Ingrese el nombre del estudiante: ")
    estudiante["nombre"] = nuevo_nombre
    print(f"Nombre actualizado a: **{nuevo_nombre}**")

def registrar_nota():
    
    print("\n////Registrar Notas////")
    
    while True:
        try:
            cantidad_notas_str = input("¿Cuántas notas desea ingresar ahora?: ")
            cantidad = int(cantidad_notas_str)
            if cantidad > 0:
                break
            else:
                print("Debe ingresar al menos una nota.")
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")
            
    for i in range(cantidad):
        while True:
            try:
                # Se utiliza (i + 1) para mostrar el número de nota
                nota = float(input(f"Ingrese la Nota #{i + 1} (0.0 a 5.0): "))
                if 0.0 <= nota <= 5.0:
                    estudiante["notas"].append(nota)
                    print(f"Nota {nota:.1f} registrada.")
                    break
                else:
                    print("Nota fuera del rango (0.0 - 5.0).")
            except ValueError:
                print("Entrada inválida. Use un número.")
    
    print(f"Se registraron {cantidad} notas al estudiante.")
    
def mostrar_notas():
    print("\n////Detalle de Notas Registradas////")
    notas = estudiante["notas"]
    if not notas:
        print("No hay notas registradas.")
        return
    print(f"Notas de **{estudiante['nombre']}** ({len(notas)} en total):")
    for indice, nota in enumerate(notas):
        print(f"  Nota #{indice + 1}: {nota:.2f}")


def ver_promedio():
    """Calcula el promedio y determina el estado."""
    notas = estudiante["notas"]
    if not notas:
        print("No hay notas registradas aún.")
        return

    promedio = sum(notas) / len(notas)
    estado = "APROBADO" if promedio >= 3.0 else "REPROBADO"
    
    print("\n///Promedio y Estado///")
    print(f"Notas registradas: {notas}")
    print(f"**Promedio: {promedio:.2f}**")
    print(f"Estado: **{estado}**")
# Función Principal con el Menú
def iniciar_aplicacion():
    opcion = ""
    print("¡Bienvenido al Sistema de Notas!")
    
    while opcion != "5":
        print("\n" + "="*30)
        print("    SISTEMA BÁSICO DE NOTAS")
        print("="*30)
        print("1. Registrar Ingreso/Estudiante")
        print("2. Registrar Nota")
        print("3. Ver Promedio")
        print("4. Mostrar notas registradas")
        print("5. Salir")
        
        opcion = input("Seleccione una opción (1-5): ")
        
        if opcion == '1':
            registrar_ingreso()
        elif opcion == '2':
            registrar_nota()
        elif opcion == '3':
            ver_promedio()
        elif opcion == '4':
            mostrar_notas()  # ¡Llamada a la nueva función!
        elif opcion == '5':
            print("¡Gracias por usar la aplicación!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
            print("Opción no válida. Intente de nuevo.")

# Ejecutar la aplicación

iniciar_aplicacion()