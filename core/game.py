import pygame
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from screens.menu_screen import MenuScreen
from screens.game_screen import GameScreen

class Game:
    """Clase principal que controla la inicialización, bucle de eventos y pantallas del juego."""

    def __init__(self):
        """Inicializa Pygame, configura la ventana y establece la pantalla inicial."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Traffic Dodge")
        self.clock = pygame.time.Clock()
        self.running = True

        # Iniciar en la pantalla de menú
        self.current_screen = MenuScreen(self)

    def change_screen(self, new_screen):
        """
        Cambia la pantalla actual del juego.
        
        :param new_screen: Instancia de la nueva pantalla (heredada de BaseScreen).
        """
        self.current_screen = new_screen

    def run(self):
        """Bucle principal de ejecución del juego."""
        while self.running:
            # Medir tiempo delta (dt) transcurrido en segundos limitando a los FPS definidos
            dt = self.clock.tick(FPS) / 1000.0

            # 1. Obtener eventos generales del sistema
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            # Delegar el manejo de eventos a la pantalla activa
            self.current_screen.handle_events(events)

            # 2. Actualizar la lógica de la pantalla activa
            self.current_screen.update(dt)

            # 3. Renderizar la pantalla activa
            self.screen.fill((0, 0, 0))  # Limpiar con negro
            self.current_screen.draw(self.screen)
            pygame.display.flip()

        pygame.quit()
