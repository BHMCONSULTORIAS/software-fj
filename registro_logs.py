"""
registro_logs.py
Configuración del archivo de logs. Es el ÚNICO uso de archivos del
sistema (no se emplean bases de datos).
"""
import logging
import os

# Carpeta y archivo donde se guardarán los eventos y errores
RUTA_LOGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
ARCHIVO_LOG = os.path.join(RUTA_LOGS, "software_fj.log")


def obtener_logger() -> logging.Logger:
    """Crea (una sola vez) y devuelve el logger del sistema."""
    # Se crea la carpeta de logs si todavía no existe
    os.makedirs(RUTA_LOGS, exist_ok=True)
    logger = logging.getLogger("SoftwareFJ")
    # Evita duplicar manejadores si la función se llama varias veces
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        manejador = logging.FileHandler(ARCHIVO_LOG, mode="a", encoding="utf-8")
        formato = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(message)s", "%Y-%m-%d %H:%M:%S"
        )
        manejador.setFormatter(formato)
        logger.addHandler(manejador)
    return logger


# Logger global reutilizado por todos los módulos
logger = obtener_logger()
