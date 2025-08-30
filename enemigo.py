import pygame
import random
import math

class Enemigo:
    def __init__(self, ancho_ventana, alto_ventana):
        self.ancho = 80
        self.alto = 80
        self.velocidad = 5
        self.color = "purple"
        self.ancho_ventana = ancho_ventana
        self.alto_ventana = alto_ventana

        # Posiciona al enemigo en un borde aleatorio
        borde = random.choice(['arriba', 'abajo', 'izquierda', 'derecha'])

        if borde == 'arriba':
            self.x = random.randint(0, ancho_ventana - self.ancho)
            self.y = -self.alto
        elif borde == 'abajo':
            self.x = random.randint(0, ancho_ventana - self.ancho)
            self.y = alto_ventana
        elif borde == 'izquierda':
            self.x = -self.ancho
            self.y = random.randint(0, alto_ventana - self.alto)
        elif borde == 'derecha':
            self.x = ancho_ventana
            self.y = random.randint(0, alto_ventana - self.alto)

        # Calcula la dirección hacia un punto aleatorio del lado contrario
        destino_x = random.randint(0, ancho_ventana)
        destino_y = random.randint(0, alto_ventana)

        # Calcula la dirección del movimiento
        delta_x = destino_x - self.x
        delta_y = destino_y - self.y
        distancia = math.sqrt(delta_x**2 + delta_y**2)
        self.dx = (delta_x / distancia) * self.velocidad
        self.dy = (delta_y / distancia) * self.velocidad

        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        self.imagen = pygame.image.load("media/malo.webp")
        self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto))

    def dibujar(self, ventana):
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        ventana.blit(self.imagen, (self.x, self.y))

    def movimiento(self):
        self.x += self.dx
        self.y += self.dy