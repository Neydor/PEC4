"""
Módulo para el Ejercicio 7.
Creación de un grafo de conexiones entre los 5 mejores equipos históricos utilizando networkx.
"""
from typing import List
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
try:
    import config
except ModuleNotFoundError:
    from src import config

def graf(data: pd.DataFrame, selected_teams: List[str]) -> None:
    """
    Crea y guarda un grafo de conexiones entre los equipos seleccionados.

    Args:
        dataframe con los datos del dataset
        lista de los 5 equipos con mejor puntuacion acumulada
    """
    mask = data["HomeTeam"].isin(selected_teams) & data["AwayTeam"].isin(selected_teams)
    filtered_data = data[mask]
    connections = {}
    for _, row in filtered_data.iterrows():
        t1, t2 = sorted([row["HomeTeam"], row["AwayTeam"]])
        pair = (t1, t2)
        connections[pair] = connections.get(pair, 0) + 1

    graph_value = nx.Graph()

    for team in selected_teams:
        graph_value.add_node(team)
    for (t1, t2), weight in connections.items():
        graph_value.add_edge(t1, t2, weight=weight)

    plt.figure(figsize=(10, 8))

    pos = nx.circular_layout(graph_value)

    nx.draw(
        graph_value,
        pos,
        with_labels=True,
        node_color="orange",
        node_size=8000,
        font_size=10,
        font_weight="bold",
        edge_color="black",
        width=2.0
    )
    edge_labels = {(u, v): f"{d['weight']}" for u, v, d in graph_value.edges(data=True)}
    nx.draw_networkx_edge_labels(
        graph_value,
        pos,
        edge_labels=edge_labels,
        font_size=11,
        font_color="darkred",
        font_weight="bold"
    )

    plt.title(
        "Partidos Jugados entre los 5 Mejores Equipos",
        fontsize=14,
        fontweight="bold"
    )
    plt.tight_layout()

    filename = config.get_image_path("ex7")
    plt.savefig(filename)
    plt.close()
