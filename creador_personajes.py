from menu_comidas import mostrar_menu

def creador_personajes():
    """
    Mini-proyecto: Creador de personajes personalizado.
    El usuario elige raza, profesión y trasfondo que afectan las estadísticas.
    """
    
    # Definir categorías con bonificaciones
    razas = {
        "Humano": {"fuerza": 5, "inteligencia": 5, "resistencia": 5},
        "Elfo": {"fuerza": 2, "inteligencia": 8, "resistencia": 4},
        "Enano": {"fuerza": 7, "inteligencia": 3, "resistencia": 9}
    }
    
    profesiones = {
        "Caballero": {"fuerza": 10, "inteligencia": 2, "resistencia": 8},
        "Hechicero": {"fuerza": 1, "inteligencia": 12, "resistencia": 3},
        "Cazador": {"fuerza": 6, "inteligencia": 5, "resistencia": 7}
    }
    
    trasfondos = {
        "Noble": {"fuerza": 3, "inteligencia": 4, "resistencia": 2},
        "Campesino": {"fuerza": 4, "inteligencia": 2, "resistencia": 5},
        "Viajero": {"fuerza": 5, "inteligencia": 3, "resistencia": 6}
    }
    
    personajes = []
    
    while True:
        print("\n" + "="*50)
        print("CREADOR DE PERSONAJES".center(50))
        print("="*50)
        
        # Elegir raza
        nombres_razas = list(razas.keys())
        indice_raza = mostrar_menu(nombres_razas, "ELIGE TU RAZA")
        raza_elegida = nombres_razas[indice_raza]
        
        # Elegir profesión
        nombres_profesiones = list(profesiones.keys())
        indice_profesion = mostrar_menu(nombres_profesiones, "ELIGE TU PROFESIÓN")
        profesion_elegida = nombres_profesiones[indice_profesion]
        
        # Elegir trasfondo
        nombres_trasfondos = list(trasfondos.keys())
        indice_trasfondo = mostrar_menu(nombres_trasfondos, "ELIGE TU TRASFONDO")
        trasfondo_elegido = nombres_trasfondos[indice_trasfondo]
        
        # Calcular estadísticas finales
        fuerza = 10 + razas[raza_elegida]["fuerza"] + profesiones[profesion_elegida]["fuerza"] + trasfondos[trasfondo_elegido]["fuerza"]
        inteligencia = 10 + razas[raza_elegida]["inteligencia"] + profesiones[profesion_elegida]["inteligencia"] + trasfondos[trasfondo_elegido]["inteligencia"]
        resistencia = 10 + razas[raza_elegida]["resistencia"] + profesiones[profesion_elegida]["resistencia"] + trasfondos[trasfondo_elegido]["resistencia"]
        
        # Guardar personaje
        personaje = {
            "raza": raza_elegida,
            "profesion": profesion_elegida,
            "trasfondo": trasfondo_elegido,
            "fuerza": fuerza,
            "inteligencia": inteligencia,
            "resistencia": resistencia
        }
        personajes.append(personaje)
        
        # Mostrar resultado
        print("\n" + "="*50)
        print("TU PERSONAJE HA SIDO CREADO".center(50))
        print("="*50)
        print(f"Raza:         {raza_elegida}")
        print(f"Profesión:    {profesion_elegida}")
        print(f"Trasfondo:    {trasfondo_elegido}")
        print("-"*50)
        print(f"Fuerza:       {fuerza}")
        print(f"Inteligencia: {inteligencia}")
        print(f"Resistencia:  {resistencia}")
        print("="*50)
        
        # Preguntar si continuar
        continuar = input("\n¿Deseas crear otro personaje? (s/n): ").lower()
        if continuar != "s":
            print(f"\nTotal de personajes creados: {len(personajes)}")
            break

# Ejecutar
if __name__ == "__main__":
    creador_personajes()
