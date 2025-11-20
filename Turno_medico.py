# Estudiante: Juan Carlos Moreira Valencia
# Ejercicio 1: Sistema de turnos médicos

turnos = []   

while True:
    print("\n--- SISTEMA DE TURNOS MÉDICOS ---")
    print("1. Agregar paciente")
    print("2. Atender paciente")
    print("3. Mostrar cola")
    print("4. Salir")

    op = input("Opción: ")

    if op == "1":
        nombre = input("Nombre: ")
        edad = input("Edad: ")
        esp = input("Especialidad: ")
        turnos.append((nombre, edad, esp))
        print("Paciente agregado.")

    elif op == "2":
        if turnos:
            print("Atendiendo:", turnos.pop(0))
        else:
            print("No hay pacientes en la cola.")

    elif op == "3":
        print("Pacientes en espera:")
        for p in turnos:
            print(p)

    elif op == "4":
        break

    else:
        print("Opción incorrecta.")
