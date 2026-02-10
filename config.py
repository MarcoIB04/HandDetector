import json
from pathlib import Path

_RUTA_CONFIG = Path(__file__).parent / "config.json" #Ruta del archivo de configuración

with _RUTA_CONFIG.open("r", encoding="utf-8") as f: #Abrir el archivo de configuración
    _CONFIG = json.load(f) #Cargar el archivo de configuración

def get_config(): #Función para obtener la configuración    
    return _CONFIG #Retornar la configuración

    