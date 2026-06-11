"""
Módulo de pruebas unitarias para el Ejercicio 6.
"""
import unittest
import pandas as pd
from src.exercises.ex6 import fun_total_goals

class TestTotalGoals(unittest.TestCase):
    """
    Clase de pruebas unitarias para verificar el funcionamiento de la funcion fun_total_goals.
    """

    def test_fun_total_goals_basic(self) -> None:
        """
        Prueba basica que valida la suma de goles locales, visitantes y totales de un conjunto controlado.
        """
        mock_data = pd.DataFrame({
            "FTHG": [1, 2, 0, 3],  
            "FTAG": [0, 1, 2, 1]   
        })

        expected_home = 6
        expected_away = 4
        expected_total = 10

        home_g, away_g, total_g = fun_total_goals(mock_data)

        self.assertEqual(home_g, expected_home, "La suma de goles locales es incorrecta.")
        self.assertEqual(away_g, expected_away, "La suma de goles visitantes es incorrecta.")
        self.assertEqual(total_g, expected_total, "La suma de goles totales es incorrecta.")

if __name__ == "__main__":
    unittest.main()
