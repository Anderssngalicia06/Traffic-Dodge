import pygame
from screens.base_screen import BaseScreen
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, HIGHLIGHT_COLOR, TEXT_COLOR

class PauseScreen(BaseScreen):
    """Pantalla de superposición para pausar el juego."""

    def __init__(self, game, game_screen):
        """
        Inicializa la pantalla de pausa guardando la referencia de la pantalla de juego activa.
        
        :param game: Instancia principal de la clase Game.
        :param game_screen: Instancia de la pantalla de juego (GameScreen) actual.
        """
        super().__init__(game)
        self.game_screen = game_screen
        
        # Inicializar fuentes
        self.title_font = pygame.font.Font(None, 60)
        self.prompt_font = pygame.font.Font(None, 28)

    def handle_events(self, events):
        """
        Maneja los comandos de reanudación y retorno al menú principal.
        
        :param events: Lista de eventos de Pygame.
        """
        for event in events:
            if event.type == pygame.KEYDOWN:
                # Reanudar partida con P o ESC
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    self.game.change_screen(self.game_screen)
                # Volver al menú principal con M
                elif event.key == pygame.K_m:
                    from screens.menu_screen import MenuScreen
                    self.game.change_screen(MenuScreen(self.game))

    def update(self, dt):
        """
        La pausa congela el juego, por lo que no se actualiza ningún estado.
        
        :param dt: Tiempo transcurrido.
        """
        pass

    def draw(self, surface):
        """
        Dibuja el estado de juego congelado y dibuja encima la capa de pausa translúcida.
        
        :param surface: Superficie de dibujo de Pygame.
        """
        # 1. Dibujar el juego congelado de fondo
        self.game_screen.draw(surface)

        # 2. Dibujar el filtro semitransparente oscuro
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        # Gris azulado con canal alfa de 180 (opaco/translúcido)
        overlay.fill((44, 62, 80, 180))
        surface.blit(overlay, (0, 0))

        # 3. Dibujar textos informativos centrados
        # Título "PAUSA"
        title_surf = self.title_font.render("PAUSA", True, HIGHLIGHT_COLOR)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        surface.blit(title_surf, title_rect)

        # Prompt "P o ESC para Continuar"
        resume_surf = self.prompt_font.render("P o ESC para Continuar", True, TEXT_COLOR)
        resume_rect = resume_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        surface.blit(resume_surf, resume_rect)

        # Prompt "M para Menú Principal"
        menu_surf = self.prompt_font.render("M para Menú Principal", True, TEXT_COLOR)
        menu_rect = menu_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        surface.blit(menu_surf, menu_rect)
