# Traffic Dodge - Documento de Diseño (design.md)

Este documento describe la arquitectura de software, el diseño de entidades y pantallas, el manejo del estado, el sistema de dificultad y el bucle principal de ejecución de "Traffic Dodge".

---

## 1. Arquitectura de Directorios
El proyecto se estructurará de forma modular para desacoplar la lógica de configuración, las entidades del juego, las diferentes pantallas y el bucle principal.

```
traffic_dodge/
│
├── main.py                 # Punto de entrada del videojuego
│
├── config/                 # Parámetros constantes y configuraciones del sistema
│   ├── __init__.py
│   └── settings.py         # Dimensiones, colores, FPS, rutas de assets, carriles
│
├── core/                   # Núcleo del motor de juego y control de flujo
│   ├── __init__.py
│   ├── game.py             # Clase Game (bucle principal, control de pantallas)
│   └── state.py            # Enumeración de estados del juego
│
├── entities/               # Entidades dinámicas e interactivas del juego
│   ├── __init__.py
│   ├── car.py              # Clase base opcional para vehículos
│   ├── player.py           # Clase PlayerCar (jugador)
│   └── traffic.py          # Clase TrafficCar (obstáculos/enemigos)
│
└── screens/                # Vistas y pantallas independientes
    ├── __init__.py
    ├── base_screen.py      # Clase abstracta base para pantallas
    ├── menu_screen.py      # Pantalla de inicio / Menú principal
    ├── game_screen.py      # Pantalla de juego (gameplay activo)
    ├── pause_screen.py     # Superposición / Pantalla de pausa
    └── game_over_screen.py # Pantalla de fin de juego
```

---

## 2. Diagrama de Estados del Juego
El flujo del juego se gestionará mediante una máquina de estados básica.

```mermaid
stateDiagram-v2
    [*] --> MENU : Iniciar aplicación
    
    MENU --> PLAYING : Presionar ENTER / Tecla Espacio
    MENU --> [*] : Cerrar ventana / Salir
    
    PLAYING --> PAUSED : Presionar ESC o P
    PAUSED --> PLAYING : Presionar ESC o P (Reanudar)
    PAUSED --> MENU : Presionar M (Menú Principal)
    
    PLAYING --> GAME_OVER : Vidas == 0
    
    GAME_OVER --> PLAYING : Presionar R (Reiniciar)
    GAME_OVER --> MENU : Presionar M (Menú Principal)
    GAME_OVER --> [*] : Cerrar ventana / Salir
```

---

## 3. Configuración del Juego (`config/settings.py`)
Valores por defecto para estandarizar el comportamiento del juego:
- **Pantalla:** Ancho de `480 px`, Alto de `640 px`, FPS de `60`.
- **Carriles (3):**
  - Ancho de carril: `100 px`.
  - Posiciones X centrales de carriles: `140 px` (izq), `240 px` (centro), `340 px` (der) considerando acotamiento lateral de `90 px` en los extremos.
- **Colores:**
  - Carretera: Gris oscuro (`#2c3e50`)
  - Líneas de carril: Amarillo/Blanco parpadeante (`#f1c40f` / `#ecf0f1`)
  - Fondo de interfaz: Oscuro translúcido (`#2c3e50` con canal alfa)
  - Texto destacado: Verde menta o Naranja vibrante para el marcador.

---

## 4. Diseño de Pantallas (`screens/`)

### 4.1 BaseScreen (`base_screen.py`)
Clase abstracta de la cual heredan todas las demás pantallas. Define la interfaz común:
- `handle_events(events)`: Procesa las pulsaciones de teclas y eventos de la pantalla actual.
- `update(dt)`: Ejecuta la lógica del estado (física, movimiento, variables).
- `draw(surface)`: Dibuja los elementos en la ventana de Pygame.

### 4.2 MenuScreen (`menu_screen.py`)
- Muestra el logotipo "TRAFFIC DODGE" en el centro superior.
- Muestra instrucciones: "Usa FLECHAS o A/D para moverte. Esquiva el tráfico".
- Animación de texto parpadeante: "Presiona ENTER para Empezar".

### 4.3 GameScreen (`game_screen.py`)
- Controla el fondo en movimiento (carretera en scroll vertical).
- Instancia y actualiza a `PlayerCar` y la lista de `TrafficCar`.
- Controla el temporizador de generación (*spawner*) de tráfico.
- Dibuja el HUD:
  - **Puntos:** Ubicado en la esquina superior derecha.
  - **Vidas:** Representado con iconos de corazones o texto en la esquina superior izquierda.

### 4.4 PauseScreen (`pause_screen.py`)
- Se dibuja como un filtro semitransparente sobre la pantalla de juego activa.
- Muestra el texto "PAUSA" y opciones:
  - `P` o `ESC` para continuar.
  - `M` para volver al menú principal.

### 4.5 GameOverScreen (`game_over_screen.py`)
- Pantalla de fondo oscuro estático.
- Muestra en letras grandes "FIN DE JUEGO".
- Muestra la puntuación final obtenida.
- Opciones: "Presiona R para Reiniciar" o "M para Menú Principal".

---

## 5. Diseño de Entidades (`entities/`)

### 5.1 PlayerCar (`entities/player.py`)
Representa el coche controlado por el usuario.
- **Atributos:**
  - `rect`: Rectángulo físico de colisión (`pygame.Rect`). Dimensiones recomendadas: `50 px x 80 px`.
  - `current_lane`: Entero `[0, 1, 2]` que indica el carril actual. Comienza en `1` (carril central).
  - `target_x`: Coordenada X del carril al que se está moviendo (para transiciones suaves).
  - `lives`: Inicializado en `3`.
  - `invincible`: Booleano para evitar recibir daño continuo tras colisionar.
  - `invincibility_timer`: Temporizador de inmunidad (1.5 segundos).
- **Métodos:**
  - `move_left()`: Si `current_lane > 0`, resta 1 y actualiza `target_x`.
  - `move_right()`: Si `current_lane < 2`, suma 1 y actualiza `target_x`.
  - `update(dt)`: Mueve la coordenada X del coche de forma suave hacia `target_x`. Maneja el parpadeo de invencibilidad si está activo.
  - `take_damage()`: Reduce `lives` en 1 y activa la invencibilidad temporal si no está ya activo.

### 5.2 TrafficCar (`entities/traffic.py`)
Representa los obstáculos generados aleatoriamente.
- **Atributos:**
  - `rect`: Rectángulo físico. Dimensiones: `50 px x 80 px`.
  - `lane`: Carril asignado al nacer.
  - `speed`: Velocidad vertical de caída (píxeles por segundo o por frame).
  - `color`: Elegido aleatoriamente de una lista en la configuración para dar variedad visual.
- **Métodos:**
  - `update(dt)`: Incrementa la posición Y del coche (`rect.y += speed * dt`).
  - `is_off_screen()`: Devuelve `True` si el coche ha superado el límite inferior de la pantalla (para ser eliminado de la memoria).

---

## 6. Reglas de Dificultad Progresiva
El juego incrementa su dificultad en base al tiempo de supervivencia transcurrido en el `GameScreen`:

1. **Velocidad de Tráfico:**
   - Velocidad Inicial: `300 px/s` (aprox. `5 px/frame` a 60 FPS).
   - Incremento: `+15 px/s` (aprox `+0.25 px/frame`) por cada 10 segundos transcurridos.
   - Velocidad Máxima: `720 px/s` (aprox. `12 px/frame`).
2. **Frecuencia de Aparición (Spawn Rate):**
   - Intervalo Inicial: `1.6 segundos` entre coches de tráfico.
   - Reducción: Multiplicar el intervalo actual por `0.94` cada 15 segundos.
   - Intervalo Mínimo: `0.7 segundos`.
3. **Generación Múltiple (Dificultad Alta):**
   - Si la puntuación supera los `1000` puntos, existe un `25%` de probabilidad de que aparezcan 2 coches de tráfico simultáneamente en carriles diferentes en el mismo ciclo de spawn, garantizando siempre dejar al menos 1 carril libre para el paso del jugador.

---

## 7. Estructura del Loop Principal (`core/game.py`)
El loop principal corre a 60 FPS fijos y delega las operaciones a la pantalla activa actual.

```python
# Estructura lógica simplificada del bucle de juego
import pygame
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from core.state import GameState
from screens.menu_screen import MenuScreen
from screens.game_screen import GameScreen

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Traffic Dodge")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Gestor de pantallas
        self.current_screen = MenuScreen(self)
        
    def change_screen(self, new_screen):
        self.current_screen = new_screen
        
    def run(self):
        while self.running:
            # Obtener tiempo transcurrido en segundos (dt)
            dt = self.clock.tick(FPS) / 1000.0
            
            # 1. Entrada de eventos
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
            
            # Delegar eventos a la pantalla activa
            self.current_screen.handle_events(events)
            
            # 2. Actualización de Lógica
            self.current_screen.update(dt)
            
            # 3. Renderizado
            self.screen.fill((0, 0, 0)) # Limpiar pantalla
            self.current_screen.draw(self.screen)
            pygame.display.flip()
            
        pygame.quit()
```
