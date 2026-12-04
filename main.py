import pygame
import random
import math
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

# Player
playerImg = pygame.image.load("./assets/actors/player.png")
playerImg = pygame.transform.scale(playerImg, (65, 75))  # resizing
playerX= 370   # position x
playerY= 480   # position y
playerSpeed = 0

# Enemy
EnemyImg = pygame.image.load("./assets/actors/enemy.png")
EnemyImg = pygame.transform.scale(EnemyImg, (60, 70))  # resizing
EnemyX= random.randint(100, 700)   # position x
EnemyY= random.randint(50, 150)    # position y
EnemySpeed_x = 0.3
EnemySpeed_y = 40

# Bullet
BulletImg = pygame.image.load("./assets/actors/bullet.png")
BulletImg = pygame.transform.scale(BulletImg, (30, 30))  # resizing
BulletX= 0   # position x
BulletY=  480   # position y
BulletSpeed_x = 0
BulletSpeed_y = 1
BulletState = "ready"

score = 0

def player(x, y):
    screen.blit(playerImg,(x, y))

def Enemy(x, y):
    screen.blit(EnemyImg,(x, y))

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

    # updating player position
    if EnemyX < 0:
        EnemySpeed_x = 0.3
        EnemyY += EnemySpeed_y
    elif EnemyX > 736:
        EnemySpeed_x = -0.3
        EnemyY += EnemySpeed_y
    EnemyX += EnemySpeed_x

    # Bullet Movement
    if BulletY <= 0:
        BulletY = 480
        BulletState = "ready"
    if BulletState == "fire":
        fire_bullet(BulletX, BulletY)
        BulletY -= BulletSpeed_y

    collision = isCollision(EnemyX, EnemyY, BulletX, BulletY)
    if collision:
        BulletX = 480
        BulletState = "ready"
        score += 1
        print(score)
        EnemyX = random.randint(100, 700)  # position x
        EnemyY = random.randint(50, 150)

    Enemy(EnemyX, EnemyY)
    player(playerX, playerY)

    pygame.display.update()