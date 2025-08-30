import pygame
from personaje import Cubo
from enemigo import Enemigo
from item import Item
import random
import time  # Importa el módulo de tiempo

pygame.init()

pygame.mixer.init()  # PARA SONIDOS

ANCHO = 1000
ALTO = 800
VENTANA = pygame.display.set_mode([ANCHO, ALTO])  # Generamos la pantalla
FPS = 60  # FPS general para el juego

# Fuente para letras en pantalla
FUENTE = pygame.font.SysFont("Comic Sans", 40)

# Creamos sonidos para el juego

SONIDO_FONDO = pygame.mixer.Sound('audio/fondo.mp3')  # Sonido de fondo
MUERTE_NAVE = pygame.mixer.Sound('audio/muertenave.wav')
VIDA_EXTRA = pygame.mixer.Sound('audio/vida.mp3')

# Reproduce el sonido de fondo en bucle
SONIDO_FONDO.play(loops=-1)  # -1 significa bucle infinito

jugando = True

reloj = pygame.time.Clock()  # Reloj interno para medir tiempos

vida = 1  # vida del personaje
tiempo_inicio = time.time()  # Guardamos el tiempo de inicio del juego

tiempo_pasado = 0  # Iniciamos el tiempo en cero
tiempo_entre_enemigos = 350  # Tiempo entre generación de enemigos

tiempo_pasado_vidas = 0
tiempo_entre_vidas = 20  # Tiempo entre generación de ítems

cubo = Cubo(ANCHO / 2, ALTO/2)  # Ajustamos al personaje

# Listas de los objetos del juego
enemigos = []
items = []

enemigos.append(Enemigo(ANCHO, ALTO))
items.append(Item(ANCHO, ALTO))

def gestionar_teclas(teclas):
    if teclas[pygame.K_w]:
        cubo.y -= cubo.velocidad
    if teclas[pygame.K_UP]:
        cubo.y -= cubo.velocidad

    if teclas[pygame.K_s]:
        cubo.y += cubo.velocidad
    if teclas[pygame.K_DOWN]:
        cubo.y += cubo.velocidad

    if teclas[pygame.K_a]:
        cubo.x -= cubo.velocidad
    if teclas[pygame.K_LEFT]:
        cubo.x -= cubo.velocidad

    if teclas[pygame.K_d]:
        cubo.x += cubo.velocidad
    if teclas[pygame.K_RIGHT]:
        cubo.x += cubo.velocidad


while jugando and vida > 0:
    reloj.tick(FPS)
    
    # Calcular el tiempo transcurrido
    tiempo_actual = time.time()
    tiempo_transcurrido = int(tiempo_actual - tiempo_inicio)
    
    tiempo_pasado += reloj.get_time()  # Tiempo desde el último frame

    if tiempo_pasado > tiempo_entre_enemigos:
        enemigos.append(Enemigo(ANCHO, ALTO))
        tiempo_pasado = 0
        tiempo_pasado_vidas += 1
        if tiempo_pasado_vidas >= 30:
            items.append(Item(ANCHO, ALTO))
            tiempo_pasado_vidas = 0

    eventos = pygame.event.get()  # HACER CLICK, MOVER, CERRAR, ETC.

    teclas = pygame.key.get_pressed()  # Lista de teclas pulsadas

    texto_vida = FUENTE.render(f"Vidas: {vida}", True, "white")
    texto_tiempo = FUENTE.render(f"Tiempo: {tiempo_transcurrido}", True, "white")

    gestionar_teclas(teclas)

    for evento in eventos:
        if evento.type == pygame.QUIT:
            jugando = False

    VENTANA.fill("black")
    
    cubo.dibujar(VENTANA)  # Dibujamos al personaje

    for enemigo in enemigos:
        enemigo.dibujar(VENTANA)
        enemigo.movimiento()

        if pygame.Rect.colliderect(cubo.rect, enemigo.rect):
            vida -= 1
            MUERTE_NAVE.play()
            enemigos.remove(enemigo)
                
        if enemigo.y > ALTO or enemigo.x < -enemigo.ancho or enemigo.x > ANCHO:
            enemigos.remove(enemigo)

    for item in items:
        item.dibujar(VENTANA)
        item.movimiento()

        if pygame.Rect.colliderect(item.rect, cubo.rect):
            items.remove(item)
            VIDA_EXTRA.play()
            enemigos.clear()
            # Aquí podrías agregar lógica para lo que ocurre cuando el cubo recoge un ítem
            
        if item.y > ALTO or item.x < -item.ancho or item.x > ANCHO:
            items.remove(item)

    VENTANA.blit(texto_vida, (20, 20))  # IMPRIME OBJETO EN PANTALLA
    VENTANA.blit(texto_tiempo, (20, 50))  # IMPRIME OBJETO EN PANTALLA

    pygame.display.update()  # EJECUTA LA PANTALLA CONSTANTEMENTE

pygame.time.delay(int(MUERTE_NAVE.get_length() * 800)) 

pygame.quit()

quit()
