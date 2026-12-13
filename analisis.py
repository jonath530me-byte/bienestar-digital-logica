"""Funciones que calculan. No piden datos ni imprimen: reciben valores y devuelven un resultado.

Cada registro es una tupla con este patrón: (fecha, app, horas)
Ejemplo: ("2026-12-12", "TikTok", 2.5)
"""


def calcular_total(registros):
    """Suma las horas de todos los registros."""
    # map toma cada registro y se queda solo con las horas.
    return sum(map(lambda registro: registro[2], registros))


def horas_del_dia(registros, fecha):
    """Suma las horas registradas en una fecha."""
    # filter deja pasar solo los registros de esa fecha.
    del_dia = filter(lambda registro: registro[0] == fecha, registros)
    return calcular_total(del_dia)


def calcular_promedio_diario(registros):
    """Divide el total de horas para la cantidad de días distintos."""
    dias = []
    for fecha, app, horas in registros:
        if fecha not in dias:
            dias.append(fecha)

    if len(dias) == 0:
        return 0
    return calcular_total(registros) / len(dias)


def agrupar_por_app(registros):
    """Devuelve un diccionario con el total de horas de cada app."""
    totales = {}
    for fecha, app, horas in registros:
        if app in totales:
            totales[app] = totales[app] + horas
        else:
            totales[app] = horas
    return totales


def buscar_app_mas_usada(totales):
    """Devuelve una tupla (app, horas) con la app de mayor uso."""
    app_mayor = ""
    horas_mayor = 0
    for app, horas in totales.items():
        if horas > horas_mayor:
            app_mayor = app
            horas_mayor = horas
    return app_mayor, horas_mayor


def clasificar_uso(promedio, meta):
    """Compara el promedio diario con la meta de la persona."""
    if promedio <= meta:
        return "DENTRO DE LA META"
    elif promedio <= meta * 1.5:
        return "SOBRE LA META"
    else:
        return "MUY SOBRE LA META"


def crear_recomendaciones(registros, meta):
    """Devuelve una lista de consejos según el nivel de uso."""
    promedio = calcular_promedio_diario(registros)
    nivel = clasificar_uso(promedio, meta)
    app, horas_app = buscar_app_mas_usada(agrupar_por_app(registros))
    consejos = []

    if nivel == "DENTRO DE LA META":
        consejos.append("Vas bien: mantén tu rutina actual.")
    else:
        exceso = promedio - meta
        consejos.append(f"Reduce {exceso:.2f} horas al día para llegar a tu meta.")
        consejos.append(f"Empieza por {app}: es la app que más usas.")

        if nivel == "MUY SOBRE LA META":
            consejos.append("Baja poco a poco: prueba con 30 minutos menos cada día.")
            consejos.append("Deja el celular fuera del dormitorio al dormir.")

    # Si una sola app ocupa la mitad del tiempo o más, se avisa.
    if horas_app >= calcular_total(registros) / 2:
        consejos.append(f"{app} ocupa la mitad de tu tiempo o más: ponle un límite diario.")

    return consejos
