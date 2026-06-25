import pygame
from screens.base_screen import BaseScreen
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, HIGHLIGHT_COLOR, TEXT_COLOR

class MenuScreen(BaseScreen):
    """Pantalla básica para el menú de inicio del juego."""

    def __init__(self, game):
        """
        Inicializa la pantalla del menú, cargando las fuentes necesarias.
        
        :param game: Instancia de la clase principal Game.
        """
        super().__init__(game)
        # Inicializar fuentes
        self.title_font = pygame.font.Font(None, 60)
        self.prompt_font = pygame.font.Font(None, 32)

    def handle_events(self, events):
        """
        Escucha si se presiona la tecla ENTER.
        
        :param events: Lista de eventos de Pygame.
        """
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    print("Cambiar a GameScreen")
                    from screens.game_screen import GameScreen
                    self.game.change_screen(GameScreen(self.game))

    def update(self, dt):
        """
        Lógica del menú (por ahora sin cambios).
        
        :param dt: Tiempo delta.
        """
        pass

    def draw(self, surface):
        """
        Dibuja los textos del menú centrados en la pantalla.
        
        :param surface: Superficie de dibujo de Pygame.
        """
        # Limpiar la pantalla con un color oscuro
        surface.fill((20, 20, 20))

        # Renderizar el título "TRAFFIC DODGE"
        title_surf = self.title_font.render("TRAFFIC DODGE", True, HIGHLIGHT_COLOR)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        surface.blit(title_surf, title_rect)

        # Renderizar el prompt "Presiona ENTER para Empezar"
        prompt_surf = self.prompt_font.render("Presiona ENTER para Empezar", True, TEXT_COLOR)
        prompt_rect = prompt_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        surface.blit(prompt_surf, prompt_rect)
