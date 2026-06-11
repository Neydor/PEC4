"""
Configuración global del proyecto y funciones auxiliares
"""
import os
from datetime import datetime

nom_alumne: str = "Neydor_Gildardo_Avila_Navarrete"
date_time: str = datetime.now().strftime('%Y%m%d_%H%M%S')

def get_image_path(exercise_name: str) -> str:
    """
    Genera la ruta completa para la imagen generada de un ejercicio,
    almacenándola en la carpeta 'src/exercises/img'.
    Crea el directorio 'img' si no existe.

    Args:
        String con nombre o código del ejercicio (ej. "ex1", "ex2").

    Returns:
        String con ruta completa del archivo de imagen.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    img_dir = os.path.join(current_dir, "exercises", "img")
    os.makedirs(img_dir, exist_ok=True)
    return os.path.join(img_dir, f"grafica_{exercise_name}_{nom_alumne}_{date_time}.png")
