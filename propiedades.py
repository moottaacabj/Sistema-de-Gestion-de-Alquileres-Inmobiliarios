from validaciones import elegir, leer_entero
from math import isfinite


# Datos permitidos por el sistema
TIPOS = ["Casa", "Departamento"]

CIUDADES = [
    "Resistencia",
    "Corrientes",
    "Paso de la Patria",
    "Empedrado",
    "Sáenz Peña"
]

ESTADOS = ["Disponible", "Alquilada", "No disponible"]


def leer_precio(mensaje):
    while True:
        dato = input(mensaje).strip().replace(",", ".")
        try:
            precio = float(dato)
            if isfinite(precio) and precio > 0:
                return precio
        except ValueError:
            pass
        print("Ingresá un precio positivo sin separador de miles.")


def leer_descripcion():
    texto = input("Descripción: ").strip()
    while not texto:
        texto = input("La descripción es obligatoria. Volvé a ingresarla: ").strip()
    return texto


def registrar_propiedad(propiedades):
    # Incluimos las bajas para que sus identificadores nunca se reutilicen.
    mayor = 0
    for p in propiedades:
        if p["id"] > mayor:
            mayor = p["id"]

    nueva = {
        "id": mayor + 1,
        "tipo": elegir("Tipo de vivienda", TIPOS),
        "ciudad": elegir("Ciudad", CIUDADES),
        "precio": leer_precio("Alquiler mensual (sin separador de miles): $"),
        "habitaciones": leer_entero("Habitaciones (0 para monoambiente): ", 0),
        "descripcion": leer_descripcion(),
        "estado": "Disponible",
        "activa": True
    }
    propiedades.append(nueva)
    print("Propiedad registrada con ID", nueva["id"])


def mostrar_propiedades(propiedades, solo_disponibles=False):
    hay_resultados = False
    for p in propiedades:
        if not p["activa"]:
            continue
        if solo_disponibles and p["estado"] != "Disponible":
            continue
        hay_resultados = True
        print(f"\nID {p['id']} | {p['tipo']} en {p['ciudad']} | {p['estado']}")
        print(f"Alquiler mensual: ${p['precio']} | Habitaciones: {p['habitaciones']}")
        print("Descripción:", p["descripcion"])
    if not hay_resultados:
        print("No hay propiedades para mostrar.")


def buscar_activa_por_id(propiedades):
    numero = leer_entero("ID de la propiedad: ")
    for p in propiedades:
        if p["id"] == numero:
            if p["activa"]:
                return p
            print("La propiedad está dada de baja.")
            return None
    print("No existe una propiedad con ese ID.")
    return None


def modificar_propiedad(propiedades):
    p = buscar_activa_por_id(propiedades)
    if p is None:
        return

    mostrar_propiedades([p])
    campos = ["Tipo", "Ciudad", "Precio", "Habitaciones", "Descripción", "Volver"]
    while True:
        campo = elegir("¿Qué querés modificar?", campos)
        if campo == "Volver":
            return
        if campo == "Tipo":
            p["tipo"] = elegir("Nuevo tipo", TIPOS)
        elif campo == "Ciudad":
            p["ciudad"] = elegir("Nueva ciudad", CIUDADES)
        elif campo == "Precio":
            p["precio"] = leer_precio("Nuevo precio mensual: $")
        elif campo == "Habitaciones":
            p["habitaciones"] = leer_entero("Cantidad de habitaciones: ", 0)
        elif campo == "Descripción":
            p["descripcion"] = leer_descripcion()
        print("Dato actualizado.")


def cambiar_estado(propiedades):
    p = buscar_activa_por_id(propiedades)
    if p is not None:
        p["estado"] = elegir("Nuevo estado", ESTADOS)
        print("Estado actualizado:", p["estado"])


def dar_de_baja(propiedades):
    p = buscar_activa_por_id(propiedades)
    if p is not None:
        mostrar_propiedades([p])
        if elegir("¿Confirmás la baja?", ["Sí", "No"]) == "Sí":
            p["activa"] = False
            print("Propiedad dada de baja.")
