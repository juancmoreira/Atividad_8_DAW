# Estudiante: Juan Carlos Moreira Valencia
# Ejercicio 4: Encuesta de satisfacción


respuestas = []

while True:
    print("\n--- ENCUESTA ---")
    print("1. Agregar respuesta")
    print("2. Media de satisfacción")
    print("3. Comentarios negativos")
    print("4. Salir")

    op = input("Opción: ")

    if op == "1":
        cliente = input("Cliente: ")
        puntuacion = float(input("Puntuación (0-10): "))
        comentario = input("Comentario: ")
        respuestas.append((cliente, puntuacion, comentario))

    elif op == "2":
        if respuestas:
            media = sum(r[1] for r in respuestas) / len(respuestas)
            print("Media:", media)

    elif op == "3":
        for r in respuestas:
            if r[1] < 5:
                print("Comentario negativo:", r)

    elif op == "4":
        break
