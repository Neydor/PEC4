"""
Módulo para el Ejercicio 5.
Cálculo de la clasificación global histórica y determinación del ganador histórico.
"""
from typing import Tuple
import pandas as pd
import numpy as np

def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Añade las columnas de puntos conseguidos como local y visitante a cada partido.

    Args:
        dataframe con los datos del dataset

    Returns:
        dataframe con las nuevas columnas points_home y points_away
    """
    df_with_points = data.copy()

    conds_home = [
        df_with_points["FTR"] == "H",
        df_with_points["FTR"] == "A",
        df_with_points["FTR"] == "D"
    ]
    scores_home = [3, 0, 1]
    df_with_points["points_home"] = np.select(conds_home, scores_home, default=0)

    conds_away = [
        df_with_points["FTR"] == "A",
        df_with_points["FTR"] == "H",
        df_with_points["FTR"] == "D"
    ]
    scores_away = [3, 0, 1]
    df_with_points["points_away"] = np.select(conds_away, scores_away, default=0)

    return df_with_points

def fun_total_points(data: pd.DataFrame) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Calcula el total de puntos conseguidos y acumulados por cada equipo desde 1995.

    Args:
        dataframe con las columnas points_home y points_away añadidas

    Returns:
        Tupla con una serie y un dataframe ordenados con los puntos de los equipos
    """
    home_pts = data.groupby("HomeTeam")["points_home"].sum()
    away_pts = data.groupby("AwayTeam")["points_away"].sum()

    total_pts = home_pts.add(away_pts, fill_value=0).astype(int)
    total_pts = total_pts.sort_values(ascending=False)

    df_total_pts = total_pts.to_frame(name="Points")
    df_total_pts.index.name = "Team"

    return total_pts, df_total_pts

def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """
    Devuelve el ganador de esta liga historica y acumulada.

    Args:
        dataframe ordenado con los puntos de los equipos

    Returns:
        nombre del equipo con mayor puntuacion
    """
    return str(df_total_points.index[0])
