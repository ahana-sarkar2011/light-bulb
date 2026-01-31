import pygame
pygame.init()

WIDTH = 400
HEIGHT = 500


off = pygame.image.load("lesson 4-animations/images/off lightbulb.png")
offs = pygame.transform.scale(off,(400,500))
on = pygame.image.load("lesson 4-animations/images/on lightbulb.png")
ons = pygame.transform.scale(on,(400,500))

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("red")
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    screen.blit(offs,(0,0))
    pygame.display.update()
    pygame.time.wait(1000)
    screen.blit(ons,(0,0))
    pygame.display.update()
    pygame.time.wait(1000)