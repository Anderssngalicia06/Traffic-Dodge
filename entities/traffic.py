import random
import pygame
from config.settings import LANE_X, SCREEN_HEIGHT, TRAFFIC_COLORS

class TrafficCar:
    """Clase que representa los coches de tráfico (obstáculos)."""

    def __init__(self, speed=300):
        """
        Inicializa los atributos de un coche de tráfico de forma aleatoria.
        
        :param speed: Velocidad vertical del coche en píxeles por segundo.
        """
        # Elegir un carril aleatorio (0, 1 o 2)
        self.lane = random.randint(0, 2)
        
        # Crear el rectángulo físico de 50x80 píxeles
        self.rect = pygame.Rect(0, 0, 50, 80)
        
        # Posicionar centrado en el carril elegido y justo encima del borde superior
        self.rect.centerx = LANE_X[self.lane]
        self.rect.bottom = 0

        # Velocidad de descenso
        self.speed = speed

        # Elegir un color aleatorio de la paleta de colores de tráfico
        self.color = random.choice(TRAFFIC_COLORS)

    def update(self, dt):
        """
        Desplaza el coche hacia abajo basándose en la velocidad y el delta de tiempo.
        
        :param dt: Tiempo transcurrido en segundos.
        """
        self.rect.y += self.speed * dt

    def is_off_screen(self):
        """
        Comprueba si el coche ha salido completamente de la pantalla por la parte inferior.
        
        :return: True si el coche está fuera de la pantalla, False en caso contrario.
        """
        return self.rect.y > SCREEN_HEIGHT
