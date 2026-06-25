# Parámetros constantes y configuraciones del sistema

# Dimensiones de la pantalla
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 640
FPS = 60

# Configuración de carriles
LANE_WIDTH = 100
# Posiciones X centrales de los 3 carriles (izquierdo, centro, derecho)
LANE_X = (140, 240, 340)

# Colores en formato RGB/RGBA
ROAD_COLOR = (44, 62, 80)          # Gris oscuro (#2c3e50)
LANE_LINE_YELLOW = (241, 196, 15)  # Amarillo (#f1c40f)
LANE_LINE_WHITE = (236, 240, 241)   # Blanco (#ecf0f1)
LANE_LINE_COLOR = LANE_LINE_YELLOW

# Fondo de interfaz (oscuro translúcido con canal alfa)
UI_BG_COLOR = (44, 62, 80, 200)

# Colores de texto e iluminación
TEXT_COLOR = (236, 240, 241)        # Blanco (#ecf0f1)
HIGHLIGHT_COLOR = (46, 204, 113)    # Verde menta (#2ecc71)

# Colores para vehículos de tráfico (obstáculos)
TRAFFIC_COLORS = (
    (231, 76, 60),   # Rojo (#e74c3c)
    (230, 126, 34),  # Naranja (#e67e22)
    (155, 89, 182),  # Púrpura (#9b59b6)
    (26, 188, 156),  # Turquesa (#1abc9c)
    (241, 196, 15)   # Amarillo (#f1c40f)
)

