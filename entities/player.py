import pygame
from config.settings import LANE_X, SCREEN_HEIGHT

class PlayerCar:
    """Clase que representa el coche del jugador."""

    def __init__(self):
        """Inicializa los atributos del coche del jugador."""
        # Rectángulo físico del coche: 50x80 píxeles
        self.rect = pygame.Rect(0, 0, 50, 80)
        
        # Carril inicial: 1 (carril central de 0, 1, 2)
        self.current_lane = 1
        
        # Posicionar el coche centrado en el carril inicial y cerca de la parte inferior
        self.rect.centerx = LANE_X[self.current_lane]
        self.rect.bottom = SCREEN_HEIGHT - 40

        # Posicionamiento preciso flotante y destino para movimiento suave
        self.target_x = float(self.rect.centerx)
        self.x_float = float(self.rect.centerx)

        # Atributos de juego
        self.lives = 3
        self.invincible = False
        self.invincibility_timer = 0.0

    def move_left(self):
        """Mueve al jugador un carril a la izquierda si no está en el límite."""
        if self.current_lane > 0:
            self.current_lane -= 1
            self.target_x = float(LANE_X[self.current_lane])

    def move_right(self):
        """Mueve al jugador un carril a la derecha si no está en el límite."""
        if self.current_lane < 2:
            self.current_lane += 1
            self.target_x = float(LANE_X[self.current_lane])

    def take_damage(self):
        """
        Resta una vida al jugador si no está en estado invencible
        y activa la invulnerabilidad temporal.
        """
        if not self.invincible:
            self.lives -= 1
            self.invincible = True
            self.invincibility_timer = 1.5
            print(f"¡Colisión detectada! Vidas restantes: {self.lives}")

    def update(self, dt):
        """
        Actualiza el temporizador de inmunidad y la posición en pantalla.
        
        :param dt: Tiempo transcurrido en segundos.
        """
        # Manejar el temporizador de invencibilidad
        if self.invincible:
            self.invincibility_timer -= dt
            if self.invincibility_timer <= 0:
                self.invincible = False
                self.invincibility_timer = 0.0

        # Movimiento suave hacia target_x con velocidad lateral constante de 800 px/s
        diff = self.target_x - self.x_float
        if diff != 0:
            step = 800 * dt
            if abs(diff) <= step:
                self.x_float = self.target_x
            else:
                self.x_float += step if diff > 0 else -step
            self.rect.centerx = int(self.x_float)
