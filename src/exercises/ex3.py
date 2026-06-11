"""
Módulo para el Ejercicio 3.
Cálculo de la distribución de goles en casa y fuera de casa y generación de gráficas.
"""
from typing import Tuple
import pandas as pd
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def goals_distribution(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la distribucion de goles marcados por los equipos locales y visitantes.

    Args:
        dataframe con los datos del dataset

    Returns:
        Tupla de dataframes con el conteo de goles locales y visitantes
    """
    distr_goals_home = data["FTHG"].value_counts().sort_index().to_frame(name="Partidos")
    distr_goals_home.index.name = "FTHG"

    distr_goals_away = data["FTAG"].value_counts().sort_index().to_frame(name="Partidos")
    distr_goals_away.index.name = "FTAG"

    return distr_goals_home, distr_goals_away

def plot_goals_distribution(distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame) -> None:
    """
    Dibuja y guarda un grafico con dos subplots representando la distribucion de goles.

    Args:
        dataframe con la distribucion de goles locales
        dataframe con la distribucion de goles visitantes
    """
    _, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    axes[0].bar(
        distr_goals_home.index,
        distr_goals_home["Partidos"],
        color="orange",
        edgecolor="black"
    )
    axes[0].set_title("Goles de Equipos Locales (FTHG)")
    axes[0].set_xlabel("Número de Goles")
    axes[0].set_ylabel("Número de Partidos")
    axes[0].set_xticks(distr_goals_home.index)
    axes[0].grid(axis="y", linestyle="--", alpha=0.7)

    axes[1].bar(
        distr_goals_away.index,
        distr_goals_away["Partidos"],
        color="green",
        edgecolor="black"
    )
    axes[1].set_title("Goles de Equipos Visitantes (FTAG)")
    axes[1].set_xlabel("Número de Goles")
    axes[1].set_xticks(distr_goals_away.index)
    axes[1].grid(axis="y", linestyle="--", alpha=0.7)

    plt.suptitle("Distribución de Goles (1995-2025)", fontsize=14)
    plt.tight_layout()

    filename = config.get_image_path("ex3")
    plt.savefig(filename)
    plt.close()
