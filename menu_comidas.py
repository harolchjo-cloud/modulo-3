def mostrar_menu(opciones, titulo):
    """
    Muestra un menú de opciones y retorna el índice seleccionado.
    
    Args:
        opciones: Lista de opciones a mostrar
        titulo: Título del menú
    
    Returns:
        int: Índice de la opción seleccionada
    """
    print(f"\n{'='*40}")
    print(f"{titulo:^40}")
    print(f"{'='*40}\n")
    
    for i, opcion in enumerate(opciones, 1):
        print(f"{i}. {opcion}")
    
    while True:
        try:
            seleccion = int(input("\nIngresa el número de tu opción: "))
            if 1 <= seleccion <= len(opciones):
                return seleccion - 1
            else:
                print(f"Por favor, ingresa un número entre 1 y {len(opciones)}")
        except ValueError:
            print("Entrada inválida. Ingresa un número.")

# Programa principal
comidas = ["Pizza", "Hamburguesa", "Tacos", "Sushi", "Pasta"]
indice_elegido = mostrar_menu(comidas, "ELIGE TU COMIDA FAVORITA")
comida_favorita = comidas[indice_elegido]
print(f"\n¡Excelente elección! Elegiste: {comida_favorita}\n")
