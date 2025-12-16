#import lib
import pygame
import random
#init
pygame.init ()
#create screen
screen=pygame.display.set_mode((800,600))
#set title
pygame.display.set_caption("space invender")
#player
playerimg=pygame.image.load("spaceship (1).png")
player_X=370
player_Y=450
playerX_change =0
#rock
rock_img=pygame.image.load("asteroid.png")
rock_X=370
rock_Y=50
#bullet
bullet_img=pygame.image.load("bullet.png")
bullet_X=370
bullet_Y=450
bulletX_change =0
bullet_state = "ready"
#display score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)

textX = 10
testY = 10
# Game Over
over_font = pygame.font.Font('freesansbold.ttf', 64)
#display player
def player(x,y):
    screen.blit(playerimg, (x,y))
#display Rock
def rock(x,y):
    screen.blit(rock_img,(x,y)) 
#display Rock
def bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img,(x,y))   
running=True
while running:
    screen.fill((0,0,0))
    for event in  pygame.event.get():
        #get event
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                 playerX_change = -1
            if event.key==pygame.K_RIGHT:
                 playerX_change = 1
            if event.key == pygame.K_SPACE:
                if bullet_state is "ready":
                    # Get the current x cordinate of the spaceship
                     bullet_X=player_X
                     bullet(bullet_X, bullet_Y)
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                playerX_change=0
#game exit button
        if event.type == pygame.QUIT:
            running=False
    bullet_Y-=0.5
    #rock
    rock(rock_X,rock_Y)
    rock_Y+=0.7
    if rock_Y>=740:
        rock_Y=50
        rock_X=random.randint(0, 736)
    if bullet_state is "fire":
        bullet(bullet_X, bullet_Y)
        bullet(bullet_X-12, bullet_Y)
    if bullet_Y<=0:
        bullet_Y=600
        bullet_state = "ready"
    
    player_X += playerX_change
    if player_X <= 0:
        player_X = 0
    elif player_X >= 736:
        player_X = 736

    player(player_X,player_Y)
    pygame.display.update()
pygame.quit()
    #sarves