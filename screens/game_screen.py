import pygame
from screens.base_screen import BaseScreen
from config.settings import ROAD_COLOR, HIGHLIGHT_COLOR, TEXT_COLOR, SCREEN_WIDTH, SCREEN_HEIGHT, LANE_LINE_COLOR
from entities.player import PlayerCar
from entities.traffic import TrafficCar

class GameScreen(BaseScreen):
    """Pantalla para el gameplay activo de Traffic Dodge."""

    def __init__(self, game):
        """
        Inicializa el estado del gameplay, instanciando al jugador y configurando el tráfico.
        
        :param game: Instancia de la clase principal Game.
        """
        super().__init__(game)
        self.player = PlayerCar()
        self.traffic_cars = []
        
        # Parámetros del generador de tráfico (spawner)
        self.spawn_timer = 0.0
        self.spawn_interval = 1.6  # Segundos entre generación de coches

        # Dificultad progresiva (temporizadores e iniciales)
        self.difficulty_speed_timer = 0.0
        self.difficulty_spawn_timer = 0.0
        self.traffic_speed = 300.0

        # Puntuación del jugador
        self.score = 0.0

        # Fuente para dibujar el HUD
        self.hud_font = pygame.font.Font(None, 28)

        # Desplazamiento vertical de la carretera (scroll)
        self.road_scroll = 0.0

        # Estado del juego
        self.game_over = False

    def handle_events(self, events):
        """
        Maneja los eventos de control lateral del jugador y pausa si el juego no ha terminado.
        
        :param events: Lista de eventos de Pygame.
        """
        if self.game_over:
            return

        for event in events:
            if event.type == pygame.KEYDOWN:
                # PARTE 1 — Pantalla de Pausa (RF-08)
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    from screens.pause_screen import PauseScreen
                    self.game.change_screen(PauseScreen(self.game, self))
                    return

                # RF-01: Mover con Flechas o A/D
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    self.player.move_left()
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.player.move_right()

    def update(self, dt):
        """
        Actualiza el spawner, la posición del jugador, de los enemigos y comprueba colisiones.
        
        :param dt: Tiempo transcurrido en segundos.
        """
        if self.game_over:
            return

        # 1. Incrementar puntuación (+10 puntos por segundo de supervivencia)
        self.score += 10.0 * dt

        # 2. Actualizar scroll de la carretera basado en la velocidad actual de tráfico
        road_speed = self.traffic_speed + 100.0
        self.road_scroll = (self.road_scroll + road_speed * dt) % 70.0

        # 3. Dificultad progresiva:
        # Aumentar la velocidad del tráfico en +15 px/s cada 10 segundos (máx 720 px/s)
        self.difficulty_speed_timer += dt
        if self.difficulty_speed_timer >= 10.0:
            self.difficulty_speed_timer -= 10.0
            self.traffic_speed = min(self.traffic_speed + 15.0, 720.0)
            print(f"Dificultad: velocidad del tráfico aumentada a {self.traffic_speed} px/s")

        # Reducir el intervalo del spawner multiplicándolo por 0.94 cada 15 segundos (mín 0.7s)
        self.difficulty_spawn_timer += dt
        if self.difficulty_spawn_timer >= 15.0:
            self.difficulty_spawn_timer -= 15.0
            self.spawn_interval = max(self.spawn_interval * 0.94, 0.7)
            print(f"Dificultad: intervalo de spawn reducido a {self.spawn_interval:.2f} s")

        # 4. Generador de tráfico (spawner) utilizando la velocidad actual de la dificultad
        self.spawn_timer += dt
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0.0
            self.traffic_cars.append(TrafficCar(speed=self.traffic_speed))

        # 5. Actualizar jugador (mantiene temporizador de inmunidad e interpolación de carril)
        self.player.update(dt)

        # 6. Actualizar coches de tráfico y eliminar los que salen de pantalla
        for car in self.traffic_cars[:]:
            car.update(dt)
            if car.is_off_screen():
                self.traffic_cars.remove(car)

        # 7. Detección de colisiones
        for car in self.traffic_cars:
            if self.player.rect.colliderect(car.rect):
                self.player.take_damage()
                # PARTE 2 — Pantalla de Game Over (RF-09)
                if self.player.lives <= 0:
                    self.game_over = True
                    from screens.game_over_screen import GameOverScreen
                    self.game.change_screen(GameOverScreen(self.game, int(self.score)))
                    break

    def draw(self, surface):
        """
        Limpia el fondo y renderiza en pantalla al jugador, coches del tráfico y el HUD.
        
        :param surface: Superficie de dibujo de Pygame.
        """
        # Dibujar carretera (fondo gris oscuro)
        surface.fill(ROAD_COLOR)

        # PARTE 3 — Pulido estético (scroll vertical de las dos líneas divisorias de carriles)
        for x in (190, 290):
            y = -70.0 + self.road_scroll
            while y < SCREEN_HEIGHT:
                pygame.draw.rect(surface, LANE_LINE_COLOR, (x - 2, int(y), 4, 40))
                y += 70.0

        # Dibujar coches de tráfico con su color aleatorio asignado
        for car in self.traffic_cars:
            pygame.draw.rect(surface, car.color, car.rect)

        # Dibujar jugador (rectángulo azul)
        # Si es invencible, parpadea visualmente usando el temporizador
        if not self.player.invincible or int(self.player.invincibility_timer * 10) % 2 == 0:
            pygame.draw.rect(surface, (52, 152, 219), self.player.rect)

        # Dibujar HUD
        # Vidas (esquina superior izquierda, texto rojo pastel/blanco)
        lives_text = f"Vidas: {self.player.lives}"
        lives_surf = self.hud_font.render(lives_text, True, (231, 76, 60))
        surface.blit(lives_surf, (20, 20))

        # Puntos (esquina superior derecha, texto verde menta destacado)
        score_text = f"Puntos: {int(self.score)}"
        score_surf = self.hud_font.render(score_text, True, HIGHLIGHT_COLOR)
        score_rect = score_surf.get_rect(topright=(SCREEN_WIDTH - 20, 20))
        surface.blit(score_surf, score_rect)
