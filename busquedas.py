from propiedades import CIUDADES, TIPOS, elegir, leer_entero, leer_precio, mostrar_propiedades


def filtrar(propiedades, ciudad=None, tipo=None, maximo=None, habitaciones=None):
    # Un filtro con valor None no limita la búsqueda.
    resultados = []
    for p in propiedades:
        if not p["activa"]:
            continue
        if ciudad is not None and p["ciudad"] != ciudad:
            continue
        if tipo is not None and p["tipo"] != tipo:
            continue
        if maximo is not None and p["precio"] > maximo:
            continue
        if habitaciones is not None and p["habitaciones"] != habitaciones:
            continue
        resultados.append(p)
    return resultados


def buscar_propiedades(propiedades):
    criterio = elegir("Buscar por", ["Ciudad", "Tipo", "Precio máximo", "Habitaciones", "Volver"])
    if criterio == "Volver":
        return
    if criterio == "Ciudad":
        resultados = filtrar(propiedades, ciudad=elegir("Ciudad", CIUDADES))
    elif criterio == "Tipo":
        resultados = filtrar(propiedades, tipo=elegir("Tipo", TIPOS))
    elif criterio == "Precio máximo":
        limite = leer_precio("Alquiler máximo mensual: $")
        resultados = filtrar(propiedades, maximo=limite)
    else:
        cantidad = leer_entero("Cantidad exacta de habitaciones: ", 0)
        resultados = filtrar(propiedades, habitaciones=cantidad)
    mostrar_propiedades(resultados)
