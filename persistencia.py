import json
import os
from datetime import datetime
from github_sync import GitHubSync
from config import GITHUB_CONFIG

ARCHIVO_PARTIDAS = "partidas.json"
github_sync = None

def inicializar_github():
    """Inicializa la conexión con GitHub."""
    global github_sync
    try:
        github_sync = GitHubSync(
            GITHUB_CONFIG["token"],
            GITHUB_CONFIG["usuario"],
            GITHUB_CONFIG["repositorio"]
        )
        print("✓ Conexión GitHub establecida")
        return True
    except:
        print("✗ No se pudo conectar con GitHub")
        return False

def guardar_partida(guerrero, guardar_en_github=False):
    """
    Guarda la partida en archivo local y opcionalmente en GitHub.
    
    Args:
        guerrero: Datos del guerrero
        guardar_en_github: Si es True, también sincroniza con GitHub
    """
    guerrero['fecha_guardado'] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    # Cargar partidas existentes
    partidas = []
    if os.path.exists(ARCHIVO_PARTIDAS):
        try:
            with open(ARCHIVO_PARTIDAS, 'r') as f:
                partidas = json.load(f)
        except:
            partidas = []
    
    # Agregar nueva partida
    partidas.append(guerrero)
    
    # Guardar
    with open(ARCHIVO_PARTIDAS, 'w') as f:
        json.dump(partidas, f, indent=4)
    
    print(f"Partida de {guerrero['nombre']} guardada localmente.")
    
    # Sincronizar con GitHub si está habilitado
    if guardar_en_github and github_sync:
        github_sync.subir_partida(guerrero)

def cargar_partida(desde_github=False):
    """
    Carga una partida guardada.
    
    Args:
        desde_github: Si es True, carga desde GitHub
    
    Returns:
        dict: Datos del guerrero cargado o None
    """
    if desde_github and github_sync:
        partidas = github_sync.listar_partidas_github()
    else:
        if not os.path.exists(ARCHIVO_PARTIDAS):
            print("No hay partidas guardadas.")
            return None
        
        try:
            with open(ARCHIVO_PARTIDAS, 'r') as f:
                partidas = json.load(f)
        except:
            print("Error al cargar partidas.")
            return None
    
    if not partidas:
        print("No hay partidas guardadas.")
        return None
    
    if not desde_github:
        print("\nPartidas guardadas localmente:")
        for i, partida in enumerate(partidas, 1):
            print(f"{i}. {partida['nombre']} - Nivel {partida['nivel']} - {partida['fecha_guardado']}")
    
    while True:
        try:
            opcion = int(input("Elige una partida (número): ")) - 1
            if 0 <= opcion < len(partidas):
                guerrero_cargado = partidas[opcion]
                print(f"\n¡Bienvenido {guerrero_cargado['nombre']}!")
                return guerrero_cargado
            else:
                print("Opción no válida")
        except ValueError:
            print("Ingresa un número válido")
