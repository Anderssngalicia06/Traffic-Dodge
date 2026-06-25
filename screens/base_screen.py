from abc import ABC, abstractmethod

class BaseScreen(ABC):
    """Clase abstracta base para todas las pantallas del juego."""

    def __init__(self, game):
        """
        Inicializa la pantalla con una referencia a la clase Game principal.
        
        :param game: Instancia de la clase principal Game.
        """
        self.game = game

    @abstractmethod
    def handle_events(self, events):
        """
        Procesa los eventos de entrada (teclado, ratón, etc.).
        
        :param events: Lista de eventos de Pygame obtenidos mediante pygame.event.get().
        """
        pass

    @abstractmethod
    def update(self, dt):
        """
        Actualiza la lógica interna de la pantalla.
        
        :param dt: Tiempo transcurrido desde el último fotograma en segundos.
        """
        pass

    @abstractmethod
    def draw(self, surface):
        """
        Dibuja los elementos visuales de la pantalla en la superficie dada.
        
        :param surface: Superficie de destino para el renderizado (normalmente la pantalla principal).
        """
        pass
