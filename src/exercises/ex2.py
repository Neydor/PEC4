"""
Módulo para el Ejercicio 2.
Cálculo de partidos jugados por cada equipo y generación de gráficas correspondientes.
"""
import pandas as pd
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el total de partidos jugados por cada equipo de la liga.

    Args:
        dataframe con los datos del dataset

    Returns:
        dataframe con columnas Team y TotalMatches, ordenado descendente
    """
    home_counts = data["HomeTeam"].value_counts()
    away_counts = data["AwayTeam"].value_counts()

    total = home_counts.add(away_counts, fill_value=0).astype(int)
    return pd.DataFrame({
        "Team": total.index,
        "TotalMatches": total.values
    }).sort_values(by="TotalMatches", ascending=False).reset_index(drop=True)


def get_always_first_division(matches_team_total: pd.DataFrame) -> pd.DataFrame:
    """
    Obtiene los equipos que tienen el numero maximo de partidos jugados.

    Args:
        dataframe con los partidos totales de cada equipo

    Returns:
        dataframe con los equipos que tienen el maximo de partidos
    """
    max_matches = matches_team_total["TotalMatches"].max()
    return matches_team_total[matches_team_total["TotalMatches"] == max_matches]


def plot_matches_team_total(matches_team_total: pd.DataFrame) -> None:
    """
    Dibuja y guarda un grafico de barras con el total de partidos jugados por equipo.

    Args:
        dataframe con los partidos totales por equipo
    """
    df_plot = matches_team_total.sort_values(by="TotalMatches", ascending=False)

    plt.figure(figsize=(14, 6))
    plt.bar(df_plot["Team"], df_plot["TotalMatches"], color="orange", edgecolor="black")
    plt.title("Total de partidos jugados por equipo (1995-2025)")
    plt.xlabel("Equipos")
    plt.ylabel("Número de partidos")
    plt.xticks(rotation=90)
    plt.tight_layout()

    filename = config.get_image_path("ex2")
    plt.savefig(filename)
    plt.close()
