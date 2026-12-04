import pygame
import random
import math
from pygame import mixer

#initialize the pygame
pygame.init()

#Create the screen
screen = pygame.display.set_mode((800, 600))

#Title and Icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("./assets/icons/app-icon.png")
pygame.display.set_icon(icon)

#background Scene
background = pygame.image.load("./assets/background/backdrop.jpg")
background = pygame.transform.rotate(background, 90)
background = pygame.transform.scale(background, (800, 600))

# Background Sound
mixer.music.load("./assets/sounds/bgm.mp3")
mixer.music.play(-1)

# Player
playerImg = pygame.image.load("./assets/actors/player.png")
playerImg = pygame.transform.scale(playerImg, (65, 75))  # resizing
playerX= 370   # position x
playerY= 480   # position y
playerSpeed = 0

# Enemy
Image = pygame.image.load("./assets/actors/enemy.png")
Image = pygame.transform.scale(Image, (60, 70))  # resizing
EnemyImg = []
EnemyX= []
EnemyY= []
EnemySpeed_x = []
EnemySpeed_y = []
num_of_enemies = 6

for i in range(num_of_enemies):
    EnemyImg.append(Image)
    EnemyX.append(random.randint(100, 700))    # position x
    EnemyY.append(random.randint(50, 150))    # position y
    EnemySpeed_x.append(0.3)
    EnemySpeed_y.append(40)

# Bullet
BulletImg = pygame.image.load("./assets/actors/bullet.png")
BulletImg = pygame.transform.scale(BulletImg, (30, 30))  # resizing
BulletX= 0   # position x
BulletY=  480   # position y
BulletSpeed_x = 0
BulletSpeed_y = 1
BulletState = "ready"

# Score Counter
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
textX = 20
textY = 20

#game over text
over_font = pygame.font.Font("freesansbold.ttf", 64)


def game_over_text():
    over_text = over_font.render("GAME OVER", True, (100, 255, 100))
    screen.blit(over_text,(200, 250))

def showScore(x,y):
    score = font.render("Score: "+str(score_value), True, (0, 225, 0))
    screen.blit(score, (x, y))

def player(x, y):
    screen.blit(playerImg,(x, y))

def Enemy(x, y, i):
    screen.blit(EnemyImg[i],(x, y))

def fire_bullet(x, y):
    global BulletState
    BulletState = "fire"
    screen.blit(BulletImg,(x+28, y))

# collision logic function with distance formula
def isCollision(enemyX,enemyY,bulletX,bulletY):
    distance = math.sqrt((math.pow(enemyX-bulletX,2)+math.pow(enemyY-bulletY,2)))
    if distance < 27:
        return True
    else:
        return False


#game loop
running = True
while running:
    #(R,G,B)
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    #Inputs = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if BulletState == "ready":
                    # Getting the current position of the player
                    BulletX = playerX
                    mixer.Sound("./assets/sounds/shoot.mp3").play()
                    fire_bullet(BulletX, BulletY)

    # if keystroke is pressed check whether its right or left
    if pygame.key.get_pressed()[pygame.K_LEFT] or pygame.key.get_pressed()[pygame.K_a]:
        playerSpeed = -0.5
    elif pygame.key.get_pressed()[pygame.K_RIGHT] or pygame.key.get_pressed()[pygame.K_d]:
        playerSpeed = 0.5
    else:
        playerSpeed = 0



    #player clamping inside the screen
    if playerX < 0:
        playerX = 0
    elif playerX > 736:
        playerX = 736
    # updating player position
    playerX += playerSpeed

    # updating enemy position
    for i in range(num_of_enemies):
        #Game Over
        if EnemyY[i]> 400:
            for j in range(num_of_enemies):
                EnemyY[j] = 2000
            game_over_text()
            break

        if EnemyX[i] < 0:
            EnemySpeed_x[i] = 0.3
            EnemyY[i] += EnemySpeed_y[i]
        elif EnemyX[i] > 736:
            EnemySpeed_x[i] = -0.3
            EnemyY[i] += EnemySpeed_y[i]
        EnemyX[i] += EnemySpeed_x[i]
        #collision
        collision = isCollision(EnemyX[i], EnemyY[i], BulletX, BulletY)
        if collision:
            mixer.Sound("./assets/sounds/explosion.mp3").play()
            fire_bullet(BulletX, BulletY)
            BulletX = 480
            BulletState = "ready"
            score_value += 1
            EnemyX[i] = random.randint(100, 700)  # position x
            EnemyY[i] = random.randint(50, 150)
        Enemy(EnemyX[i], EnemyY[i], i)

    # Bullet Movement
    if BulletY <= 0:
        BulletY = 480
        BulletState = "ready"
    if BulletState == "fire":
        fire_bullet(BulletX, BulletY)
        BulletY -= BulletSpeed_y
    else:
        BulletY = 480


    player(playerX, playerY)
    showScore(textX,textY)
    pygame.display.update()