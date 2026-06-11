"""
Modulo principal para la ejecucion de los diferentes ejercicios de la PEC4.
"""
import os
import argparse
from typing import Tuple
import pandas as pd

from exercises.ex1 import (
    load_and_eda,
    plot_home_away_goals
)
from exercises.ex2 import (
    total_matches,
    get_always_first_division,
    plot_matches_team_total
)
from exercises.ex3 import (
    goals_distribution,
    plot_goals_distribution
)
from exercises.ex4 import (
    FTR,
    plot_FTR
)
from exercises.ex5 import (
    add_points,
    fun_total_points,
    alltime_winner
)
from exercises.ex6 import (
    fun_total_goals,
    fun_total_goals_by_team,
    fun_summary_1996_2025,
    podium,
)
from exercises.ex7 import (
    graf
)


def run_ex1(file_path: str) -> pd.DataFrame:
    """
    Ejecuta el Ejercicio 1.
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 1 ")
    print("=" * 60)
    data = load_and_eda(file_path)
    plot_home_away_goals(data)
    print("\nSe genera imagen en la carpeta img")
    return data


def run_ex2(data: pd.DataFrame) -> None:
    """
    Ejecuta el Ejercicio 2
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 2 ")
    print("=" * 60)
    matches_team_total = total_matches(data)
    print("Primeros 10 valores de partidos totales jugados:")
    print(matches_team_total.head(10))

    always_first = get_always_first_division(matches_team_total)
    print("\nEquipos que siempre han estado en Primera División:")
    print(always_first)

    plot_matches_team_total(matches_team_total)
    print("\nSe genera imagen en la carpeta img")


def run_ex3(data: pd.DataFrame) -> None:
    """
    Ejecuta el Ejercicio 3.
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 3 ")
    print("=" * 60)
    distr_goals_home, distr_goals_away = goals_distribution(data)
    print("Distribución de goles de local:")
    print(distr_goals_home)
    print("\nDistribución de goles de visitante:")
    print(distr_goals_away)

    plot_goals_distribution(distr_goals_home, distr_goals_away)
    print("\nSe genera imagen en la carpeta img")


def run_ex4(data: pd.DataFrame) -> None:
    """
    Ejecuta el Ejercicio 4
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 4 ")
    print("=" * 60)
    ftr = FTR(data)
    print("Partidos ganados/empatados/perdidos por equipos locales:")
    print(ftr)

    total_matches_count = ftr["Partidos"].sum()
    home_wins = ftr.loc["H", "Partidos"]
    pct_home_wins = (home_wins / total_matches_count) * 100
    print(f"\nPorcentaje de partidos ganados por los locales: {pct_home_wins:.2f}%")

    plot_FTR(ftr)
    print("\nSe genera imagen en la carpeta img")

def run_ex5(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Ejecuta el Ejercicio 5
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 5 ")
    print("=" * 60)
    data_pts = add_points(data)
    print("Primeros 10 registros con las columnas de puntos:")
    cols_to_print = ["Season", "HomeTeam", "AwayTeam", "FTR", "points_home", "points_away"]
    print(data_pts[cols_to_print].head(10))

    _, df_total_points = fun_total_points(data_pts)
    print("\nPrimeros 10 equipos en la clasificación acumulada:")
    print(df_total_points.head(10))

    winner = alltime_winner(df_total_points)
    print(f"\nEl ganador acumulado es: {winner}")
    return data_pts, df_total_points


def run_ex6(data_pts: pd.DataFrame, df_total_points: pd.DataFrame) -> pd.DataFrame:
    """
    Ejecuta el Ejercicio 6.
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 6 ")
    print("=" * 60)
    home_goals, away_goals, total_goals = fun_total_goals(data_pts)
    print(f"Goles totales: Locales={home_goals}, Visitantes={away_goals}, Total={total_goals}")

    (
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team,
    ) = fun_total_goals_by_team(data_pts)
    print("\nPrimeros 10 valores de goles totales por equipo:")
    print(total_goals_by_team.head(10))

    summary_df = fun_summary_1996_2025(
        df_total_points,
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team
    )
    print("\nPrimeros valores del Dataframe summary_1995_2025:")
    print(summary_df.head(10))

    podium(summary_df)
    print("\nGráfica de podio guardada en img/.")
    return summary_df


def run_ex7(data_pts: pd.DataFrame, df_total_points: pd.DataFrame) -> None:
    """
    Ejecuta el Ejercicio 7.
    """
    print("\n" + "=" * 60)
    print(" EJERCICIO 7 ")
    print("=" * 60)
    top_5_teams = list(df_total_points.head(5).index)
    print("Los 5 equipos seleccionados para el grafo son:")
    print(top_5_teams)

    graf(data_pts, top_5_teams)
    print("\nSe genera imagen en la carpeta img")


def main() -> None:
    """
    Funcion principal.
    """
    parser = argparse.ArgumentParser(description="Ejecutor incremental de la PEC4")
    parser.add_argument(
        "-ex",
        type=int,
        choices=range(1, 8),
        default=7,
        help=(
            "Número de ejercicios a ejecutar de forma incremental (del 1 al 7). "
            "Por defecto se ejecutan todos (7)."
        )
    )
    args = parser.parse_args()

    main_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(main_dir, "data", "LaLiga_Matches.csv")
    if not os.path.exists(file_path):
        file_path = os.path.join("data", "LaLiga_Matches.csv")
        if not os.path.exists(file_path):
            print("Error: No se encontró 'LaLiga_Matches.csv' en 'src/data/' ni en 'data/'.")
            return

    data = None
    if args.ex >= 1:
        data = run_ex1(file_path)
    if args.ex >= 2 and data is not None:
        run_ex2(data)
    if args.ex >= 3 and data is not None:
        run_ex3(data)
    if args.ex >= 4 and data is not None:
        run_ex4(data)
    data_pts = None
    df_total_points = None
    if args.ex >= 5 and data is not None:
        data_pts, df_total_points = run_ex5(data)
    if args.ex >= 6 and data_pts is not None and df_total_points is not None:
        run_ex6(data_pts, df_total_points)
    if args.ex >= 7 and data_pts is not None and df_total_points is not None:
        run_ex7(data_pts, df_total_points)


if __name__ == "__main__":
    main()
