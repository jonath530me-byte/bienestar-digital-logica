"""Pruebas de las funciones. Los datos son ejemplos, no resultados de la encuesta.

Uso: python -m unittest pruebas -v
"""
import os
import tempfile
import unittest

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

EJEMPLO = [
    ("2026-12-10", "Tiktok", 3.0),
    ("2026-12-10", "Whatsapp", 1.0),
    ("2026-12-11", "Tiktok", 2.0),
]


class PruebasAnalisis(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calcular_total(EJEMPLO), 6.0)

    def test_horas_de_un_dia(self):
        self.assertEqual(horas_del_dia(EJEMPLO, "2026-12-10"), 4.0)

    def test_promedio_divide_para_dias_y_no_para_registros(self):
        self.assertEqual(calcular_promedio_diario(EJEMPLO), 3.0)

    def test_promedio_sin_registros(self):
        self.assertEqual(calcular_promedio_diario([]), 0)

    def test_agrupa_y_encuentra_la_mas_usada(self):
        totales = agrupar_por_app(EJEMPLO)
        self.assertEqual(totales, {"Tiktok": 5.0, "Whatsapp": 1.0})
        self.assertEqual(buscar_app_mas_usada(totales), ("Tiktok", 5.0))

    def test_limites_de_clasificacion(self):
        self.assertEqual(clasificar_uso(2, 2), "DENTRO DE LA META")
        self.assertEqual(clasificar_uso(3, 2), "SOBRE LA META")
        self.assertEqual(clasificar_uso(3.1, 2), "MUY SOBRE LA META")

    def test_recomienda_reducir_la_diferencia(self):
        self.assertIn("Reduce 1.00 horas al día para llegar a tu meta.", crear_recomendaciones(EJEMPLO, 2))


class PruebasDatos(unittest.TestCase):
    def test_guardar_y_cargar_devuelve_lo_mismo(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "registros.json")
            self.assertEqual(cargar_registros(ruta), [])
            guardar_registros(EJEMPLO, ruta)
            self.assertEqual(cargar_registros(ruta), EJEMPLO)


if __name__ == "__main__":
    unittest.main()
