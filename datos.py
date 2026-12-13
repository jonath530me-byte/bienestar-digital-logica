"""Funciones que guardan y leen los registros en un archivo JSON."""
import json
import os

ARCHIVO = "registros.json"


def cargar_registros(ruta=ARCHIVO):
    """Lee el archivo y devuelve una lista de tuplas. Si no existe, la lista está vacía."""
    if not os.path.exists(ruta):
        return []

    with open(ruta, encoding="utf-8") as archivo:
        contenido = json.load(archivo)

    # JSON no tiene tuplas: las guarda como listas y aquí se convierten de nuevo.
    registros = []
    for fecha, app, horas in contenido:
        registros.append((fecha, app, horas))
    return registros


def guardar_registros(registros, ruta=ARCHIVO):
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(registros, archivo, ensure_ascii=False, indent=2)
