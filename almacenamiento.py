import json
import os


ARCHIVO = "propiedades.json"


def cargar_propiedades():
    if not os.path.exists(ARCHIVO):
        return []

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, OSError):
        print("No se pudieron cargar los datos.")
        return []


def guardar_propiedades(propiedades):
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(propiedades, archivo, ensure_ascii=False, indent=4)
    except OSError:
        print("No se pudieron guardar los datos.")
