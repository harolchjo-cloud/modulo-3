def gestionar_inventario(guerrero):
    """Gestiona el inventario del guerrero."""
    while True:
        print("\n" + "="*50)
        print("INVENTARIO".center(50))
        print("="*50)
        print(f"Pociones:  {guerrero['inventario']['pociones']}")
        print(f"Gemas:     {guerrero['inventario']['gemas']}")
        print(f"Escudos:   {guerrero['inventario']['escudos']}")
        print("-"*50)
        print("1. Usar Poción")
        print("2. Agregar Gema")
        print("3. Agregar Escudo")
        print("4. Salir")
        print("="*50)
        
        opcion = input("¿Qué deseas hacer?: ")
        
        if opcion == "1":
            if guerrero['inventario']['pociones'] > 0:
                curacion = 30
                guerrero['vida'] = min(guerrero['vida'] + curacion, guerrero['vida_max'])
                guerrero['inventario']['pociones'] -= 1
                print(f"\nUsaste una poción. Vida restaurada: +{curacion}")
            else:
                print("\nNo tienes pociones")
        elif opcion == "2":
            guerrero['inventario']['gemas'] += 1
            print("\nAñadiste una gema al inventario")
        elif opcion == "3":
            guerrero['inventario']['escudos'] += 1
            guerrero['defensa'] += 15
            print("\nEquipaste un escudo. Defensa +15")
        elif opcion == "4":
            break
        else:
            print("Opción no válida")
