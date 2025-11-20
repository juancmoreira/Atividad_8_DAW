# estudiante: Juan Carlos Moreira Valencia 
# Ejercicio 2: Control de asistencia 


asistentes = set()
horas = {}

while True:
    print("\n--- CONTROL DE ASISTENCIA ---")
    print("1. Registrar asistencia")
    print("2. Verificar si asistió")
    print("3. Total asistentes")
    print("4. Mostrar horas")
    print("5. Salir")

    op = input("Opción: ")

    if op == "1":
        nombre = input("Nombre: ")
        if nombre not in asistentes:
            asistentes.add(nombre)
            horas[nombre] = "hora_ingreso_simulada"
            print("Registrado.")
        else:
            print("Ya está registrado (evita duplicados).")

    elif op == "2":
        nombre = input("Nombre: ")
        print(nombre in asistentes)

    elif op == "3":
        print("Total asistentes únicos:", len(asistentes))

    elif op == "4":
        print(horas)

    elif op == "5":
        break

    else:
        print("Opción incorrecta.")
