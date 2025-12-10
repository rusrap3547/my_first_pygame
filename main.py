import pygame
import time
import random

from pygame.examples.aliens import Player

WIDTH, HEIGHT = 1000, 800
WIN  = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Game")

BG = pygame.transform.scale(pygame.image.load("assets/background.jpg"), (WIDTH, HEIGHT))

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60
PLAYER_VEL = 5

def draw(player):
    WIN.blit(BG, (0, 0,))

    pygame.draw.rect(WIN, "red", player)

    pygame.display.update()


def main():
    run = True

    clock = pygame.time.Clock()

    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    
    while run:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_VEL
            
        draw(player)
            
    pygame.quit()
    
if __name__ == "__main__":
    main()