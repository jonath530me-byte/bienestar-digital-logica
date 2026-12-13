"""Bienestar Digital: registra y analiza el tiempo de uso del celular.

Este archivo muestra el menú y habla con el usuario.
Los cálculos están en analisis.py y el guardado en datos.py.
"""
from datetime import date, datetime

from analisis import (
    agrupar_por_app,
    buscar_app_mas_usada,
    calcular_promedio_diario,
    calcular_total,
    clasificar_uso,
    crear_recomendaciones,
    horas_del_dia,
)
from datos import cargar_registros, guardar_registros

HORAS_POR_DIA = 24


def pedir_horas(mensaje):
    """Repite la pregunta hasta recibir un número mayor que 0 y de máximo 24."""
    while True:
        texto = input(mensaje).replace(",", ".")
        try:
            horas = float(texto)
        except ValueError:
            print("  Escribe un número. Ejemplo: 2.5")
            continue

        if 0 < horas <= HORAS_POR_DIA:
            return horas
        print("  Las horas deben ser mayores que 0 y máximo 24.")


def pedir_fecha():
    """Pide una fecha. Si el usuario solo presiona Enter, usa la de hoy."""
    while True:
        texto = input("Fecha (AAAA-MM-DD, Enter = hoy): ").strip()
        if texto == "":
            return str(date.today())
        try:
            fecha = datetime.strptime(texto, "%Y-%m-%d").date()
        except ValueError:
            print("  Fecha no válida. Ejemplo: 2026-12-12")
            continue

        if fecha <= date.today():
            return str(fecha)
        print("  La fecha no puede ser futura.")


def pedir_app():
    """Pide el nombre de la app. Lo unifica para que 'tiktok' y 'TikTok' sean la misma."""
    while True:
        app = input("Nombre de la app: ").strip().title()
        if app != "":
            return app
        print("  El nombre no puede estar vacío.")


def registrar_uso(registros):
    print("\n--- REGISTRAR USO ---")
    fecha = pedir_fecha()
    app = pedir_app()
    horas = pedir_horas("Horas de uso: ")

    if horas_del_dia(registros, fecha) + horas > HORAS_POR_DIA:
        print("  No se guardó: ese día pasaría de 24 horas.")
    else:
        registros.append((fecha, app, horas))
        print(f"  Registrado: {app}, {horas:.2f} h, {fecha}")


def mostrar_resumen(registros):
    print("\n--- RESUMEN ---")
    if len(registros) == 0:
        print("  Aún no hay registros. Usa la opción 1.")
        return

    totales = agrupar_por_app(registros)
    total = calcular_total(registros)
    app, horas_app = buscar_app_mas_usada(totales)

    for nombre, horas in totales.items():
        porcentaje = horas / total * 100
        print(f"  {nombre}: {horas:.2f} h ({porcentaje:.0f} %)")

    print(f"  Total: {total:.2f} h")
    print(f"  Promedio diario: {calcular_promedio_diario(registros):.2f} h")
    print(f"  App más usada: {app} ({horas_app:.2f} h)")


def mostrar_recomendaciones(registros):
    print("\n--- RECOMENDACIONES ---")
    if len(registros) == 0:
        print("  Aún no hay registros. Usa la opción 1.")
        return

    meta = pedir_horas("¿Cuál es tu meta de horas al día? ")
    promedio = calcular_promedio_diario(registros)
    print(f"  Promedio: {promedio:.2f} h | Meta: {meta:.2f} h")
    print(f"  Nivel: {clasificar_uso(promedio, meta)}")
    for consejo in crear_recomendaciones(registros, meta):
        print(f"  - {consejo}")


def main():
    try:
        registros = cargar_registros()
    except ValueError:
        print("El archivo registros.json está dañado. Corrígelo o bórralo para empezar de nuevo.")
        return

    opcion = ""
    while opcion != "4":
        print("\n===== BIENESTAR DIGITAL =====")
        print("1. Registrar uso por app")
        print("2. Ver resumen")
        print("3. Ver recomendaciones")
        print("4. Guardar y salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            registrar_uso(registros)
        elif opcion == "2":
            mostrar_resumen(registros)
        elif opcion == "3":
            mostrar_recomendaciones(registros)
        elif opcion == "4":
            guardar_registros(registros)
            print("Datos guardados. ¡Hasta pronto!")
        else:
            print("  Opción no válida. Elige del 1 al 4.")


if __name__ == "__main__":
    main()
