import pygame
import random

pygame.init()

# Ventana
ANCHO = 800
ALTO = 600

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapa el Tesoro")

player_img = pygame.image.load("assets/player.png")
player_img = pygame.transform.scale(player_img, (114, 184))

coin_img = pygame.image.load("assets/coin.png")
coin_img = pygame.transform.scale(coin_img, (50, 50))

background = pygame.image.load("assets/background.png")
background = pygame.transform.scale(background, (800, 600))

# Fuentes
fuente = pygame.font.SysFont(None, 40)

# Jugador
jugador = pygame.Rect(400, 300, 40, 40)
velocidad = 5

# Tesoro
tesoro = pygame.Rect(
    random.randint(0, ANCHO - 30),
    random.randint(0, ALTO - 30),
    30,
    30
)

# Variables
puntos = 0
tiempo_limite = 30
inicio = pygame.time.get_ticks()

reloj = pygame.time.Clock()
ejecutando = True
fin_juego = False

while ejecutando:

    reloj.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    if not fin_juego:

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]:
            jugador.x -= velocidad

        if teclas[pygame.K_RIGHT]:
            jugador.x += velocidad

        if teclas[pygame.K_UP]:
            jugador.y -= velocidad

        if teclas[pygame.K_DOWN]:
            jugador.y += velocidad

        jugador.clamp_ip(pantalla.get_rect())

        # Colisión con tesoro
        if jugador.colliderect(tesoro):
            puntos += 1

            tesoro.x = random.randint(0, ANCHO - 30)
            tesoro.y = random.randint(0, ALTO - 30)

        # Tiempo restante
        tiempo_actual = (pygame.time.get_ticks() - inicio) / 1000
        restante = max(0, tiempo_limite - int(tiempo_actual))

        if restante <= 0:
            fin_juego = True

    pantalla.blit(background, (0, 0))

    # Jugador
    pantalla.blit(player_img, jugador)

    # Tesoro
    pantalla.blit(coin_img, tesoro)

    texto_puntos = fuente.render(
        f"Puntos: {puntos}",
        True,
        (255, 255, 255)
    )
    pantalla.blit(texto_puntos, (20, 20))

    if not fin_juego:
        texto_tiempo = fuente.render(
            f"Tiempo: {restante}",
            True,
            (255, 255, 255)
        )
        pantalla.blit(texto_tiempo, (20, 60))
    else:
        gameover = fuente.render(
            f"FIN DEL JUEGO - Puntos: {puntos}",
            True,
            (255, 80, 80)
        )
        pantalla.blit(gameover, (180, 280))

    pygame.display.flip()

pygame.quit()