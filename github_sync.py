import requests
import json
import base64
from datetime import datetime

class GitHubSync:
    """Sincroniza partidas con un repositorio GitHub."""
    
    def __init__(self, token, usuario, repositorio, rama="main"):
        """
        Inicializa la conexión con GitHub.
        
        Args:
            token: Token de acceso personal de GitHub
            usuario: Nombre de usuario de GitHub
            repositorio: Nombre del repositorio
            rama: Rama del repositorio (por defecto 'main')
        """
        self.token = token
        self.usuario = usuario
        self.repositorio = repositorio
        self.rama = rama
        self.url_base = f"https://api.github.com/repos/{usuario}/{repositorio}/contents"
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json"
        }
    
    def subir_partida(self, guerrero, nombre_archivo="partidas.json"):
        """
        Sube una partida a GitHub.
        
        Args:
            guerrero: Datos del guerrero a guardar
            nombre_archivo: Nombre del archivo en GitHub
        
        Returns:
            bool: True si fue exitoso, False si hubo error
        """
        try:
            # Leer partidas existentes de GitHub
            partidas = self.descargar_partidas(nombre_archivo)
            
            # Agregar nueva partida
            guerrero['fecha_guardado'] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            partidas.append(guerrero)
            
            # Preparar contenido
            contenido = json.dumps(partidas, indent=4)
            contenido_codificado = base64.b64encode(contenido.encode()).decode()
            
            # Obtener SHA del archivo actual
            sha = self._obtener_sha(nombre_archivo)
            
            # Preparar payload
            payload = {
                "message": f"Partida guardada: {guerrero['nombre']} - Nivel {guerrero['nivel']}",
                "content": contenido_codificado,
                "branch": self.rama
            }
            
            if sha:
                payload["sha"] = sha
            
            # Realizar petición
            url = f"{self.url_base}/{nombre_archivo}"
            respuesta = requests.put(url, headers=self.headers, json=payload)
            
            if respuesta.status_code in [201, 200]:
                print(f"✓ Partida de {guerrero['nombre']} sincronizada con GitHub")
                return True
            else:
                print(f"✗ Error al sincronizar: {respuesta.status_code}")
                return False
        
        except Exception as e:
            print(f"✗ Error de conexión: {e}")
            return False
    
    def descargar_partidas(self, nombre_archivo="partidas.json"):
        """
        Descarga partidas desde GitHub.
        
        Args:
            nombre_archivo: Nombre del archivo en GitHub
        
        Returns:
            list: Lista de partidas o lista vacía si no existe
        """
        try:
            url = f"{self.url_base}/{nombre_archivo}"
            respuesta = requests.get(url, headers=self.headers)
            
            if respuesta.status_code == 200:
                data = respuesta.json()
                contenido = base64.b64decode(data['content']).decode()
                return json.loads(contenido)
            else:
                return []
        
        except Exception as e:
            print(f"Nota: {e}")
            return []
    
    def _obtener_sha(self, nombre_archivo):
        """Obtiene el SHA del archivo para actualización."""
        try:
            url = f"{self.url_base}/{nombre_archivo}"
            respuesta = requests.get(url, headers=self.headers)
            
            if respuesta.status_code == 200:
                return respuesta.json()['sha']
            return None
        except:
            return None
    
    def listar_partidas_github(self):
        """Lista todas las partidas guardadas en GitHub."""
        partidas = self.descargar_partidas()
        
        if not partidas:
            print("No hay partidas en GitHub")
            return None
        
        print("\n" + "="*50)
        print("PARTIDAS EN GITHUB".center(50))
        print("="*50)
        
        for i, partida in enumerate(partidas, 1):
            print(f"{i}. {partida['nombre']} - Nivel {partida['nivel']}")
            print(f"   Fecha: {partida.get('fecha_guardado', 'N/A')}")
            print(f"   Combates: {partida['combates_ganados']}V - {partida['combates_perdidos']}D")
        
        print("="*50)
        return partidas
