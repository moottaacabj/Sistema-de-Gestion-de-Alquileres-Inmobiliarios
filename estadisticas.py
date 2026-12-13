from propiedades import ESTADOS


def mostrar_estadisticas(propiedades):
    cantidades = {estado: 0 for estado in ESTADOS}

    for p in propiedades:
        if p["activa"]:
            cantidades[p["estado"]] += 1

    print("\n===== ESTADÍSTICAS =====")
    print("Total de propiedades activas:", sum(cantidades.values()))

    for estado in ESTADOS:
        print(estado + ":", cantidades[estado])
