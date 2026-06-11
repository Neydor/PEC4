"""
Módulo para el Ejercicio 4.
Cálculo de partidos ganados en casa, fuera o empatados y su visualización.
"""
import pandas as pd
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def FTR(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el numero de partidos ganados por locales, visitantes o empatados.

    Args:
        dataframe con los datos del dataset

    Returns:
        dataframe con el conteo de cada resultado en la columna 'Partidos'
    """
    ftr = data["FTR"].value_counts().to_frame(name="Partidos")
    return ftr

def plot_FTR(ftr: pd.DataFrame) -> None:
    """
    Dibuja y guarda un grafico de barras con los resultados de los partidos.

    Args:
        dataframe con los resultados FTR y su conteo
    """
    order = ["H", "A", "D"]
    available_indices = [idx for idx in order if idx in ftr.index]
    ftr_ordered = ftr.loc[available_indices]

    plt.figure(figsize=(8, 6))
    plt.bar(
        ftr_ordered.index,
        ftr_ordered["Partidos"],
        color=["green", "red", "grey"],
        edgecolor="black"
    )
    plt.title("Resultados a Tiempo Completo (FTR) 1995-2025")
    plt.xlabel("Resultado (H: Local, A: Visitante, D: Empate)")
    plt.ylabel("Número de Partidos")
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    filename = config.get_image_path("ex4")
    plt.savefig(filename)
    plt.close()
