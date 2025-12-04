import random

def crear_enemigo(nivel_dificultad):
    """Crea un enemigo aleatorio basado en dificultad."""
    tipos_enemigos = ["Orco", "Goblin", "Dragón", "Esqueleto", "Trol"]
    
    if nivel_dificultad == "Fácil":
        multiplicador = 0.7
    elif nivel_dificultad == "Difícil":
        multiplicador = 1.5
    else:
        multiplicador = 1.0
    
    enemigo = {
        "nombre": random.choice(tipos_enemigos),
        "vida": int(random.randint(50, 100) * multiplicador),
        "vida_max": int(random.randint(50, 100) * multiplicador),
        "ataque": int(random.randint(20, 50) * multiplicador),
        "defensa": int(random.randint(10, 30) * multiplicador)
    }
    return enemigo

def sistema_combate(guerrero):
    """Sistema de combate por turnos."""
    enemigo = crear_enemigo(guerrero['dificultad'])
    defensa_guerrero = guerrero['defensa']
    defensa_enemigo = enemigo['defensa']
    
    print("\n" + "="*50)
    print(f"¡COMBATE CONTRA {enemigo['nombre'].upper()}!".center(50))
    print("="*50)
    print(f"Tu Vida: {guerrero['vida']}/{guerrero['vida_max']}")
    print(f"Vida del Enemigo: {enemigo['vida']}/{enemigo['vida_max']}")
    
    turno = 1
    while guerrero['vida'] > 0 and enemigo['vida'] > 0:
        print(f"\n--- TURNO {turno} ---")
        
        # Turno del guerrero
        print("\n1. Ataque Normal")
        print("2. Ataque Crítico (menor precisión)")
        print("3. Defender")
        accion = input("¿Qué haces?: ")
        
        daño = 0
        if accion == "1":
            daño = max(1, random.randint(guerrero['ataque']//2, guerrero['ataque']) - defensa_enemigo//3)
            print(f"¡Atacaste! Daño: {daño}")
            defensa_guerrero = guerrero['defensa']
        elif accion == "2":
            if random.random() > 0.4:
                daño = max(1, random.randint(guerrero['ataque'], guerrero['ataque']*2) - defensa_enemigo//3)
                print(f"¡ATAQUE CRÍTICO! Daño: {daño}")
            else:
                daño = 0
                print("¡Fallo!")
            defensa_guerrero = guerrero['defensa']
        elif accion == "3":
            daño = 0
            defensa_guerrero = guerrero['defensa'] + 10
            print("¡Te defendiste! Defensa +10")
        else:
            print("Acción no válida")
            defensa_guerrero = guerrero['defensa']
        
        enemigo['vida'] -= daño
        
        # Turno del enemigo
        if enemigo['vida'] > 0:
            daño_enemigo = max(1, random.randint(enemigo['ataque']//2, enemigo['ataque']) - defensa_guerrero//3)
            print(f"\n{enemigo['nombre']} te ataca. Daño: {daño_enemigo}")
            guerrero['vida'] -= daño_enemigo
        
        print(f"\nTu Vida: {max(0, guerrero['vida'])}/{guerrero['vida_max']}")
        print(f"Vida de {enemigo['nombre']}: {max(0, enemigo['vida'])}/{enemigo['vida_max']}")
        
        turno += 1
    
    # Resultado
    print("\n" + "="*50)
    if guerrero['vida'] > 0:
        print("¡VICTORIA!".center(50))
        experiencia_ganada = random.randint(50, 150)
        oro_ganado = random.randint(100, 300)
        guerrero['experiencia'] += experiencia_ganada
        guerrero['combates_ganados'] += 1
        print(f"Experiencia: +{experiencia_ganada}")
        print(f"Oro: +{oro_ganado}")
    else:
        print("¡DERROTA!".center(50))
        guerrero['vida'] = 1
        guerrero['combates_perdidos'] += 1
    print("="*50)
