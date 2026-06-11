"""
Módulo para el Ejercicio 1.
Carga del dataset, análisis exploratorio y gráficas de goles.
"""
import pandas as pd
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def load_and_eda(file_path: str) -> pd.DataFrame:
    """
    Carga el dataset, elimina las columnas de medio tiempo y muestra informacion relevante.

    Args:
        String ruta al archivo CSV del dataset

    Returns:
        dataframe con los datos cargados y filtrados
    """
    data = pd.read_csv(file_path)

    cols_to_drop = ["HTHG", "HTAG", "HTR"]
    data = data.drop(columns=[col for col in cols_to_drop if col in data.columns])

    print("--- Primeros valores del dataset ---")
    print(data.head())
    print("\n--- Ultimos valores del dataset ---")
    print(data.tail())
    print("\n--- Informacion relevante ---")
    data.info()
    print("\n--- Estadisticas descriptivas ---")
    print(data.describe())

    return data

def plot_home_away_goals(data: pd.DataFrame) -> None:
    """
    Dibuja y guarda un boxplot con la distribucion de goles locales y visitantes.

    Args:
        dataframe con los datos del dataset
    """
    plt.figure(figsize=(8, 6))
    plt.boxplot([data["FTHG"], data["FTAG"]], labels=["Goles Casa (FTHG)", "Goles Fuera (FTAG)"])
    plt.title("Distribución de goles de Casa vs Fuera (1995-2025)")
    plt.ylabel("Goles por partido")

    filename = config.get_image_path("ex1")
    plt.savefig(filename)
    plt.close()
