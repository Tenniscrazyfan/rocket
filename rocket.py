import pygame
import time
from pygame.locals import *

pygame.init()
screen = pygame.display.set_mode((500,500))
playing = True

rocket = pygame.image.load("pro_game_developer/images/rocket.png")
backround = pygame.image.load("pro_game_developer/images/space bg.png")
font = pygame.font.SysFont("Times New Roman" , 60)

x = 100
y = 200
game_over = False

while playing :
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            playing=False
            pygame.quit()

        

        if event.type == pygame.KEYDOWN:
            if event.key == K_UP:
                y = y - 10
            if event.key == K_DOWN:
                y = y + 10
            if event.key == K_LEFT:
                x = x - 10
            if event.key == K_RIGHT:
                x = x + 10 
    
    screen.blit(backround,(0,0))
    screen.blit(rocket,(x,y))

    if game_over == False:
        y += 6.5
        time.sleep(0.2)

    if y <= 20 or y >= 480:
        game_over = True
        text1 = font.render("GAME OVER", True, ("white"))
        screen.blit(text1,(100,200))
        



    pygame.display.update()