def elegir(mensaje, opciones):
    print("\n" + mensaje)
    for i, opcion in enumerate(opciones, start=1):
        print(f"{i}. {opcion}")

    while True:
        try:
            numero = int(input("Elegí una opción: "))
            if 1 <= numero <= len(opciones):
                return opciones[numero - 1]
        except ValueError:
            pass

        print("Opción inválida. Intentá nuevamente.")


def leer_entero(mensaje, minimo=1):
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo:
                return numero
        except ValueError:
            pass

        print(f"Ingresá un número entero mayor o igual a {minimo}.")
