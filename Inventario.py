# Estudiante: Juan Carlos Moreira Valencia 
# Ejercicio 3: Inventario con diccionarios y productos agotados

inventario = {}
agotados = set()

while True:
    print("\n--- INVENTARIO TIENDA ---")
    print("1. Agregar/Reponer producto")
    print("2. Vender producto")
    print("3. Mostrar inventario")
    print("4. Mostrar agotados")
    print("5. Salir")

    op = input("Opción: ")

    if op == "1":
        p = input("Producto: ")
        c = int(input("Cantidad: "))
        inventario[p] = inventario.get(p, 0) + c
        if inventario[p] > 0 and p in agotados:
            agotados.remove(p)

    elif op == "2":
        p = input("Producto: ")
        c = int(input("Cantidad vendida: "))
        if inventario.get(p, 0) >= c:
            inventario[p] -= c
            if inventario[p] == 0:
                agotados.add(p)

    elif op == "3":
        print(inventario)

    elif op == "4":
        print(agotados)

    elif op == "5":
        break

    else:
        print("Opción incorrecta.")
