"""Resume las respuestas de la encuesta descargadas de Google Forms en CSV.

Uso: python encuesta/analizar_encuesta.py encuesta/respuestas.csv
"""
import csv
import sys

# Posición de cada pregunta en el CSV (la columna 0 es la fecha de respuesta).
EDAD, HORAS, APP, HORAS_APP, USO, QUITA_TIEMPO, CAMA, SIN_AVISO, OPINION, IDEAL, REDUCIR, USARIA = range(1, 13)

PREGUNTAS_DE_OPCIONES = (
    ("Edad", EDAD),
    ("Uso principal", USO),
    ("Le quita sueño o tiempo", QUITA_TIEMPO),
    ("Lo usa en la cama", CAMA),
    ("Lo revisa sin notificación", SIN_AVISO),
    ("Cómo considera su uso", OPINION),
    ("Ha intentado reducirlo", REDUCIR),
    ("Usaría el programa", USARIA),
)


def a_numero(texto):
    return float(texto.replace(",", "."))


def promedio(numeros):
    return sum(numeros) / len(numeros)


def contar(valores):
    """Devuelve un diccionario con cuántas veces aparece cada valor."""
    conteo = {}
    for valor in valores:
        conteo[valor] = conteo.get(valor, 0) + 1
    return conteo


def leer_respuestas(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        filas = list(csv.reader(archivo))
    return filas[1:]  # la primera fila son los títulos


def mostrar_conteo(titulo, valores):
    print(f"\n{titulo}:")
    conteo = contar(valores)
    for valor in sorted(conteo, key=conteo.get, reverse=True):
        print(f"  {valor}: {conteo[valor]} ({conteo[valor] / len(valores) * 100:.0f} %)")


def main():
    if len(sys.argv) != 2:
        print("Uso: python encuesta/analizar_encuesta.py ruta_del_csv")
        return

    respuestas = leer_respuestas(sys.argv[1])
    if not respuestas:
        print("El archivo no tiene respuestas.")
        return

    horas = [a_numero(fila[HORAS]) for fila in respuestas]
    ideal = [a_numero(fila[IDEAL]) for fila in respuestas]
    print(f"Respuestas: {len(respuestas)}")
    print(f"Uso diario estimado: promedio {promedio(horas):.2f} h, mínimo {min(horas)} h, máximo {max(horas)} h")
    print(f"Uso diario ideal: promedio {promedio(ideal):.2f} h")
    print(f"Diferencia entre lo que usan y lo ideal: {promedio(horas) - promedio(ideal):.2f} h")

    mostrar_conteo("App más usada", [fila[APP].strip().title() for fila in respuestas])
    for titulo, columna in PREGUNTAS_DE_OPCIONES:
        mostrar_conteo(titulo, [fila[columna] for fila in respuestas])

    # Patrón: ¿quienes dicen perder más sueño o tiempo también usan más horas?
    print("\nHoras promedio según cuánto les quita sueño o tiempo:")
    for frecuencia in ("Nunca", "A veces", "Casi siempre", "Siempre"):
        grupo = [a_numero(fila[HORAS]) for fila in respuestas if fila[QUITA_TIEMPO] == frecuencia]
        if grupo:
            print(f"  {frecuencia}: {promedio(grupo):.2f} h ({len(grupo)} personas)")


if __name__ == "__main__":
    main()
