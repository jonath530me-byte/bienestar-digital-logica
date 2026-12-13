# Bienestar Digital

Programa de consola en Python que registra el tiempo de uso del celular por aplicación, lo analiza y da recomendaciones según una meta diaria.

- **Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas
- **Asignatura:** Lógica de Programación (1-SOF-1C)
- **Docente:** Lilian Marlene Aman Ramos
- **Integrante:** Jonathan Isaac Morales Espinoza
- **Fecha:** 13 de diciembre de 2026

## Objetivo

Ayudar a una persona a conocer cuánto usa su celular, en qué aplicaciones y qué tan lejos está de la meta que ella misma elige.

## Funcionalidades

1. **Registrar uso por app:** pide fecha, app y horas. Rechaza textos, fechas futuras y días de más de 24 horas.
2. **Ver resumen:** muestra horas y porcentaje por app, total, promedio diario y app más usada.
3. **Ver recomendaciones:** compara el promedio con la meta y muestra consejos.
4. **Guardar y salir:** guarda los datos en `registros.json`, solo en la computadora del usuario.

## Cómo ejecutarlo

Requiere Python 3. No hay que instalar librerías.

```
python main.py
```

Para ejecutar las pruebas:

```
python -m unittest pruebas -v
```

## Organización del código

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú, validación de entradas y mensajes |
| `analisis.py` | Cálculos, clasificación y consejos |
| `datos.py` | Leer y guardar el archivo JSON |
| `pruebas.py` | Pruebas automáticas |
| `encuesta/` | Formulario y análisis de la encuesta |
| `diagramas/` | Casos de uso, flujo y arquitectura |
| `documento/` | Documento del proyecto |

## Relación con la asignatura

- **Unidad 1:** análisis del problema, casos de uso y arquitectura.
- **Unidad 2:** entorno de desarrollo, GitHub y diagramas de flujo.
- **Unidad 3:** `if`, `elif`, `else`, `while` y `for`.
- **Unidad 4:** listas, tuplas, diccionarios, funciones, `map` y `filter`.

## Diagramas

![Casos de uso](diagramas/casos_de_uso.png)
![Flujo del menú](diagramas/flujo_general.png)
![Flujo de recomendaciones](diagramas/flujo_recomendaciones.png)
![Arquitectura](diagramas/arquitectura.png)

## Limitaciones

El registro es manual y depende de lo que escribe el usuario. Los niveles son reglas del proyecto, no un diagnóstico de salud.
