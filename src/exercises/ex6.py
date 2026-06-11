"""
Módulo para el Ejercicio 6.
Cálculo de goles totales, goles por equipo, resumen de estadísticas y gráfica de podio.
"""
from typing import Tuple
import pandas as pd
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def fun_total_goals(data: pd.DataFrame) -> Tuple[int, int, int]:
    """
    Calcula el numero total de goles marcados por locales, visitantes y en total.

    Args:
        dataframe con los datos del dataset

    Returns:
        Tupla con los goles totales de locales, visitantes y en total.
    """
    home_goals = int(data["FTHG"].sum())
    away_goals = int(data["FTAG"].sum())
    total_goals = home_goals + away_goals
    return home_goals, away_goals, total_goals

def fun_total_goals_by_team(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula los goles marcados por cada equipo como local, visitante y en total.

    Args:
        dataframe con los datos del dataset

    Returns:
        Tupla con los goles marcados por cada equipo como local, visitante y en total.
    """
    home_goals_by_team = data.groupby("HomeTeam")["FTHG"].sum().to_frame(name="HomeGoals")
    home_goals_by_team.index.name = "Team"

    away_goals_by_team = data.groupby("AwayTeam")["FTAG"].sum().to_frame(name="AwayGoals")
    away_goals_by_team.index.name = "Team"

    total_goals = home_goals_by_team["HomeGoals"] + away_goals_by_team["AwayGoals"]
    total_goals_by_team = total_goals.to_frame(name="TotalGoals")
    total_goals_by_team.index.name = "Team"

    total_goals_by_team = total_goals_by_team.sort_values(by="TotalGoals", ascending=False)

    return home_goals_by_team, away_goals_by_team, total_goals_by_team

def fun_summary_1996_2025(
    total_points_by_team: pd.DataFrame,
    home_goals_by_team: pd.DataFrame,
    away_goals_by_team: pd.DataFrame,
    total_goals_by_team: pd.DataFrame
) -> pd.DataFrame:
    """
    Concatena la informacion de puntos y goles de todos los equipos.

    Args:
        dataframe con los puntos acumulados por equipo
        dataframe con los goles marcados de local
        dataframe con los goles marcados de visitante
        dataframe con los goles totales marcados

    Returns:
        dataframe consolidado y ordenado por puntos de forma descendente
    """
    summary_1996_2025 = pd.concat([
        total_points_by_team,
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team
    ], axis=1)

    summary_1996_2025 = summary_1996_2025.sort_values(by="Points", ascending=False)
    return summary_1996_2025

def podium(summary_1996_2025: pd.DataFrame) -> None:
    """
    Dibuja y guarda un grafico de barras que simula un podio con los 3 mejores equipos.

    Args:
        dataframe con el resumen estadistico ordenado por puntos
    """
    top_3 = summary_1996_2025.head(3)
    teams = list(top_3.index)
    points = list(top_3["Points"])

    # orden del podio
    podium_teams = [teams[1], teams[0], teams[2]]
    podium_points = [points[1], points[0], points[2]]
    colors = ["silver", "gold", "#cd7f32"]

    plt.figure(figsize=(8, 6))
    plt.bar([0, 1, 2], podium_points, color=colors, edgecolor="black", width=0.6)

    plt.title("Podio Histórico de La Liga (1995-2025)", fontsize=14, fontweight="bold")
    plt.ylim(0, max(podium_points) * 1.25)

    plt.xticks([])
    plt.yticks([])

    for idx, (team, pts) in enumerate(zip(podium_teams, podium_points)):
        plt.text(
            idx,
            pts + (max(podium_points) * 0.02),
            f"{team}\n({pts} pts)",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold"
        )

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)
    plt.gca().spines["left"].set_visible(False)
    plt.tight_layout()

    filename = config.get_image_path("ex6")
    plt.savefig(filename)
    plt.close()
