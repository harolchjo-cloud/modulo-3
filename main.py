import os
import sys

# Validar que los módulos requeridos existan
módulos_requeridos = ['guerrero.py', 'combate.py', 'inventario.py', 'persistencia.py', 'github_sync.py', 'config.py']
módulos_faltantes = [m for m in módulos_requeridos if not os.path.exists(m)]

if módulos_faltantes:
    print(f"✗ Error: Faltan los siguientes módulos: {', '.join(módulos_faltantes)}")
    print(f"✗ Asegúrate de estar en la carpeta: c:\\Users\\harol\\Desktop\\modulo 3 basico\\juego_rpg")
    sys.exit(1)

try:
    from guerrero import crear_guerrero_completo, subir_nivel, mostrar_estadisticas
    from combate import sistema_combate
    from inventario import gestionar_inventario
    from persistencia import guardar_partida, cargar_partida, inicializar_github
except ImportError as e:
    print(f"✗ Error al importar módulos: {e}")
    sys.exit(1)

def menu_principal():
    """Menú principal del juego RPG."""
    print("\n¿Deseas conectar con GitHub? (s/n): ")
    conectar_github = input().lower() == "s"
    
    if conectar_github:
        inicializar_github()
    
    while True:
        print("\n" + "="*50)
        print("JUEGO RPG COMPLETO".center(50))
        print("="*50)
        print("1. Nueva Partida")
        print("2. Cargar Partida Local")
        if conectar_github:
            print("3. Cargar Partida desde GitHub")
            print("4. Salir")
        else:
            print("3. Salir")
        print("="*50)
        
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            nueva_partida(conectar_github)
        elif opcion == "2":
            cargar_y_jugar(False)
        elif conectar_github and opcion == "3":
            cargar_y_jugar(True)
        elif opcion == ("4" if conectar_github else "3"):
            print("\n¡Gracias por jugar!\n")
            break
        else:
            print("Opción no válida")

def nueva_partida(conectar_github=False):
    """Inicia una nueva partida."""
    print("\n" + "="*50)
    print("CREAR NUEVO GUERRERO".center(50))
    print("="*50)
    
    nombre = input("Ingresa el nombre de tu guerrero: ")
    
    print("\nNiveles de dificultad:")
    print("1. Fácil")
    print("2. Normal")
    print("3. Difícil")
    dificultad_opcion = input("Elige dificultad (1-3): ")
    
    dificultades = {"1": "Fácil", "2": "Normal", "3": "Difícil"}
    dificultad = dificultades.get(dificultad_opcion, "Normal")
    
    guerrero = crear_guerrero_completo(nombre, dificultad)
    jugar(guerrero, conectar_github)

def cargar_y_jugar(desde_github=False):
    """Carga una partida guardada."""
    guerrero = cargar_partida(desde_github=desde_github)
    if guerrero:
        jugar(guerrero)

def jugar(guerrero, conectar_github=False):
    """Bucle principal del juego."""
    while True:
        print("\n" + "="*50)
        print(f"TURNO DE {guerrero['nombre'].upper()}".center(50))
        print("="*50)
        print("1. Ver Estadísticas")
        print("2. Gestionar Inventario")
        print("3. Combate contra enemigo")
        print("4. Subir de nivel")
        print("5. Guardar y Salir")
        print("="*50)
        
        opcion = input("¿Qué deseas hacer? (1-5): ")
        
        if opcion == "1":
            mostrar_estadisticas(guerrero)
        elif opcion == "2":
            gestionar_inventario(guerrero)
        elif opcion == "3":
            sistema_combate(guerrero)
        elif opcion == "4":
            subir_nivel(guerrero)
        elif opcion == "5":
            if conectar_github:
                print("\n¿Guardar en GitHub también? (s/n): ")
                guardar_en_github = input().lower() == "s"
                guardar_partida(guerrero, guardar_en_github=guardar_en_github)
            else:
                guardar_partida(guerrero)
            print("¡Partida guardada! Hasta luego.")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n¡Juego interrumpido! Hasta luego.")
    except Exception as e:
        print(f"\n✗ Error inesperado: {e}")
        import traceback
        traceback.print_exc()
