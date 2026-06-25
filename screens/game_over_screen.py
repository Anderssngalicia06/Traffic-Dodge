import pygame
from screens.base_screen import BaseScreen
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, HIGHLIGHT_COLOR, TEXT_COLOR

class GameOverScreen(BaseScreen):
    """Pantalla que se muestra al perder todas las vidas."""

    def __init__(self, game, score):
        """
        Inicializa la pantalla guardando la puntuación final obtenida.
        
        :param game: Instancia principal de la clase Game.
        :param score: Puntuación final obtenida (entera).
        """
        super().__init__(game)
        self.score = score
        
        # Inicializar fuentes
        self.title_font = pygame.font.Font(None, 60)
        self.score_font = pygame.font.Font(None, 36)
        self.prompt_font = pygame.font.Font(None, 28)

    def handle_events(self, events):
        """
        Procesa el comando de reinicio (R) o regreso al menú (M).
        
        :param events: Lista de eventos de Pygame.
        """
        for event in events:
            if event.type == pygame.KEYDOWN:
                # Reiniciar partida con la tecla R
                if event.key == pygame.K_r:
                    from screens.game_screen import GameScreen
                    self.game.change_screen(GameScreen(self.game))
                # Volver al menú principal con la tecla M
                elif event.key == pygame.K_m:
                    from screens.menu_screen import MenuScreen
                    self.game.change_screen(MenuScreen(self.game))

    def update(self, dt):
        """
        No hay lógica activa en la pantalla de Game Over.
        
        :param dt: Tiempo transcurrido.
        """
        pass

    def draw(self, surface):
        """
        Dibuja los textos finales en la pantalla.
        
        :param surface: Superficie de dibujo de Pygame.
        """
        # Fondo oscuro estático
        surface.fill((20, 20, 20))

        # Texto "FIN DE JUEGO"
        title_surf = self.title_font.render("FIN DE JUEGO", True, (231, 76, 60))  # Color rojo suave
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        surface.blit(title_surf, title_rect)

        # Mostrar puntuación final de forma persistente
        score_text = f"Puntuación Final: {self.score}"
        score_surf = self.score_font.render(score_text, True, HIGHLIGHT_COLOR)
        score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        surface.blit(score_surf, score_rect)

        # Instrucción para reiniciar
        restart_surf = self.prompt_font.render("Presiona R para Reiniciar", True, TEXT_COLOR)
        restart_rect = restart_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        surface.blit(restart_surf, restart_rect)

        # Instrucción para volver al menú
        menu_surf = self.prompt_font.render("Presiona M para Menú Principal", True, TEXT_COLOR)
        menu_rect = menu_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        surface.blit(menu_surf, menu_rect)
