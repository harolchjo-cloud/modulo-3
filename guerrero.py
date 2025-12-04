import random
from datetime import datetime

def crear_guerrero_completo(nombre, dificultad="Normal"):
    """
    Crea un guerrero con estadísticas aleatorias.
    
    Args:
        nombre: Nombre del guerrero
        dificultad: Nivel de dificultad (Fácil, Normal, Difícil)
    
    Returns:
        dict: Diccionario con datos del guerrero
    """
    # Ajustar rango según dificultad
    if dificultad == "Fácil":
        min_stat, max_stat = 80, 120
    elif dificultad == "Difícil":
        min_stat, max_stat = 40, 80
    else:  # Normal
        min_stat, max_stat = 60, 100
    
    guerrero = {
        "nombre": nombre,
        "nivel": 1,
        "experiencia": 0,
        "vida": random.randint(min_stat, max_stat),
        "vida_max": random.randint(min_stat, max_stat),
        "ataque": random.randint(min_stat, max_stat),
        "defensa": random.randint(min_stat, max_stat),
        "dificultad": dificultad,
        "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "inventario": {"pociones": 3, "gemas": 1, "escudos": 0},
        "combates_ganados": 0,
        "combates_perdidos": 0
    }
    return guerrero

def mostrar_estadisticas(guerrero):
    """Muestra todas las estadísticas del guerrero."""
    print("\n" + "="*50)
    print(f"ESTADÍSTICAS DE {guerrero['nombre'].upper()}".center(50))
    print("="*50)
    print(f"Nivel:              {guerrero['nivel']}")
    print(f"Experiencia:        {guerrero['experiencia']}")
    print(f"Vida:               {guerrero['vida']}/{guerrero['vida_max']}")
    print(f"Ataque:             {guerrero['ataque']}")
    print(f"Defensa:            {guerrero['defensa']}")
    print(f"Dificultad:         {guerrero['dificultad']}")
    print(f"Fecha Creación:     {guerrero['fecha_creacion']}")
    print(f"Combates Ganados:   {guerrero['combates_ganados']}")
    print(f"Combates Perdidos:  {guerrero['combates_perdidos']}")
    print("="*50)

def subir_nivel(guerrero):
    """Sistema de subida de nivel con progresión."""
    experiencia_requerida = guerrero['nivel'] * 100
    
    print(f"\nExperiencia necesaria: {experiencia_requerida}")
    print(f"Experiencia actual: {guerrero['experiencia']}")
    
    if guerrero['experiencia'] >= experiencia_requerida:
        guerrero['nivel'] += 1
        guerrero['experiencia'] = 0
        guerrero['vida_max'] += 20
        guerrero['vida'] = guerrero['vida_max']
        guerrero['ataque'] += 10
        guerrero['defensa'] += 10
        
        print(f"\n¡SUBISTE DE NIVEL! Ahora eres nivel {guerrero['nivel']}")
        print(f"Vida Max: +20 | Ataque: +10 | Defensa: +10")
    else:
        falta = experiencia_requerida - guerrero['experiencia']
        print(f"\nTe faltan {falta} puntos de experiencia")
