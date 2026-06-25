from enum import Enum, auto

class GameState(Enum):
    """Enumeración que representa los posibles estados del juego."""
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
