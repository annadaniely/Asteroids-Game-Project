# Game
import pygame
import math
import random
# pygame setup
pygame.init()
window_width = 900
window_height = 700
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Asteroid Game")
clock = pygame.time.Clock()
running = True
#imagens e variaveis
bg= pygame.image.load("sky.png").convert() #fundo imagem
bg = pygame.transform.scale(
    bg,
    (
     900, 700)
)#ajusta img de fundo as dimensoes da janela
#sprites usados
asteroide_maior= pygame.image.load("asteroid.png").convert_alpha() 
asteroide_medio= pygame.image.load("asteroide_medio.png").convert_alpha() 
ship = pygame.image.load("ship_game.png").convert_alpha() #ship imagem
fires = pygame.image.load("fires_two.png") #fogo imagem
gameover_img = pygame.image.load("gameover.png").convert_alpha()
vidas_img = pygame.image.load("vidas.png").convert_alpha()
shoot = pygame.mixer.Sound('shoot_sound.wav')
explosao = pygame.mixer.Sound('bang_sound.flac')
gameover_sound = pygame.mixer.Sound('gameover_sound.wav')
impact = pygame.mixer.Sound('impact.mp3')
#variaveis pra movimentar a
bg_size= bg.get_size()
w, h = bg_size
x = 0
y = 0
x1 = 0
y1 = -h

gameover = False
vidas = 5 
score = 0
somAtivo = True
class Player(object):
    def __init__(self):
        self.img = ship
        self.wid = self.img.get_width()
        self.hei = self.img.get_height()
        self.a = 350 #representa o X
        self.b = 400 #representa o Y       
        self.angle = 0
        self.rotateSurf = pygame.transform.rotate(self.img, self.angle)
        self.rotateRect = self.rotateSurf.get_rect()
        self.rotateRect.center = (self.a, self.b) 
        self.cosine = math.cos(math.radians(self.angle + 90)) 
        self.sine = math.sin(math.radians(self.angle + 90))
        self.head = (self.a + self.cosine * self.wid//2, self.b - self.sine * self.hei//2) 
    def draw (self, screen):
        screen.blit(self.img, [self.a, self.b, self.wid, self.hei])
        #screen.blit(self.rotateSurf, self.rotateRect)   

class fogo(object):
    def __init__(self):
        self.img = fires
        self.rect = self.img.get_rect()
        self.b = player.b - 20
        self.a = player.a + 75
    def atirar(self):
        self.b -= 7
    def draw(self, screen):
        screen.blit(self.img, (self.a, self.b))
    def tiroForaTela(self):
        if self.a < -50 or self.a > window_width or self.b > window_height or self.b < -50:
            return True

class asteroid(object):
    def __init__(self, rank):
        self.rank = rank
        if rank == 1:
            self.image = asteroide_medio
        elif rank == 2:
            self.image = asteroide_maior
        self.h = 50 * rank
        self.w = 50 * rank
        self.ranPoint = random.randrange(0, (window_width - self.w))
        self.x= self.ranPoint 
        #direção Y
        self.y = -100
        self.ydir = 1    
    def drawAsteroid(self, screen):
        screen.blit(self.image, (self.x, self.y))
    def asteroidForaTela(self):
        if self.x < -50 or self.x > window_width or self.y > window_height or self.y < -100:
            return True
        
def barraVida(vidas):
    x = 25
    y = 25
    for i in range(vidas):
        screen.blit(vidas_img, (x, y))
        x+= 50

player = Player() 
playerFogo = []
asteroids  = []
num = 0

while running:          
    # # Local para rodar o jogo 
    clock.tick(60)
    num += 1
    if not gameover:
        #player.local()
        if num % 50 == 0:
            ran = random.choice([1, 1, 2, 2])
            asteroids.append(asteroid(ran))
        for z in playerFogo:
            z.atirar()
            if z.tiroForaTela():
                playerFogo.pop(playerFogo.index(z))
        for a in asteroids:
            if num <= 1000:
                a.y += 7
            elif num <= 2000:
                a.y += 8
            elif num <=3000:
                a.y += 9
            else:
                a.y += 10
                num+=1
            if a.asteroidForaTela():
                asteroids.pop(asteroids.index(a))
            # Se o asteroid encostar na nave
            if (player.a + 10 >= a.x - 50 and player.a + 10 <= (a.x + a.w) + 20) or ((player.a + player.wid) - 10>= a.x - 10 and (player.a + player.wid) - 10 <= (a.x + a.w) + 80):
                if (player.b >= a.y + 10  and player.b + 10 <= (a.y + a.h) + 10) or ((player.b + player.hei) - 30>= a.y - 5 and (player.b + player.hei) - 30 <= (a.y + a.h)):
                    impact.play()
                    vidas -= 1
                    if vidas >=1:
                        asteroids.pop(asteroids.index(a))
                    break
        # tiro acerta asteroides
            for z in playerFogo:
                if (z.a >= (a.x - 80) and z.a <= a.x + a.w):
                    if (z.b >= a.y and z.b <= a.y + a.h):
                        if a.rank == 2:
                            explosao.play()
                            score += 50
                            na1 = asteroid(1)
                            na2 = asteroid(1)
                            na1.x = a.x + 100
                            na2.x = a.x - 100
                            na1.y = a.y
                            na2.y = a.y
                            asteroids.append(na1)
                            asteroids.append(na2)
                        else:
                            explosao.play()
                            score += 25
                        asteroids.pop(asteroids.index(a))
                        playerFogo.pop(playerFogo.index(z))

    # cenario da tela/exibição
        y1 += 1
        y += 1
        screen.blit(bg,(x,y))
        screen.blit(bg,(x1,y1))
        if y >= h:
            y = -h
        if y1 >= h:
            y1 = -h
        #desenhar player
        player.draw(screen)
        fonte = pygame.font.SysFont('Pixel', 40)
        texto_concatenado = f"Score: {score}"
        mostrarTexto = fonte.render(texto_concatenado, 1, (255, 255, 255))
        #textoJogar = f"Pressione Espaço para jogar novamente"
        #mostrarJogar = fonte.render(textoJogar, 1, (255, 255, 255))
        #desenhar tiros
        for z in playerFogo:
            z.draw(screen)
        #desenhar asteroids
        for i in asteroids:
            i.drawAsteroid(screen)
        #screen.blit(mostrarTexto, (25, 25))
        barraVida(vidas)
        screen.blit(mostrarTexto, (750, 25))
        if vidas<= 0:
            screen.blit(gameover_img, (360, 350))
            gameover_sound.play()
            gameover = True
    # controle das teclas 
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.a > 0:
            player.a -= 8
        if keys[pygame.K_RIGHT] and player.a < 700:
            player.a += 8
        if keys[pygame.K_UP] and player.b >0:
            player.b -= 8
        if keys[pygame.K_DOWN] and player.b <560:
            player.b += 8

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # controle dos tiros
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not gameover:
                    playerFogo.append(fogo())
                    shoot.play()
                else:
                    gameover = False
                    vidas = 6
                    score = 0
                    num = 0
            if event.key == pygame.K_m:
                som = not som

    pygame.display.update()

pygame.quit()