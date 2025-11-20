# Estudiante: Juan Carlos Moreira Vlencia 
# Ejercicio 5: Control de pedidos restaurante

pedidos = []

while True:
    print("\n--- PEDIDOS RESTAURANTE ---")
    print("1. Agregar pedido")
    print("2. Entregar pedido")
    print("3. Mostrar pendientes")
    print("4. Salir")

    op = input("Opción: ")

    if op == "1":
        mesa = input("Mesa: ")
        platos = input("Platos (separados por coma): ").split(",")
        total = float(input("Total: "))
        pedidos.append({"mesa": mesa, "platos": platos, "total": total})

    elif op == "2":
        if pedidos:
            print("Pedido entregado:", pedidos.pop(0))

    elif op == "3":
        for p in pedidos:
            print(p)

    elif op == "4":
        break
