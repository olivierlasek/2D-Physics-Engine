import pygame
from sys import exit
import random

from physics import World
import objects

#INITIALISATION

pygame.init()

dimensions = (800, 800)

clock = pygame.time.Clock()

screen = pygame.display.set_mode(dimensions)
pygame.display.set_caption("Physics Engine")

world = World(dimensions)

#Create Objects:

for i in range(150): world.objects.append(objects.Circle((random.uniform(0,600), random.uniform(0,600)), random.uniform(0.5,5), random.randint(5,15), 0.8, (random.uniform(-500,500), random.uniform(-500,500))))

# BORDERS

surfacebounds = [[pygame.Surface((world.dimensions[0]-world.border_width, world.border_width)), (0, 0)], 
                 [pygame.Surface((world.border_width, world.dimensions[1]-world.border_width)), (world.dimensions[0]-world.border_width, 0)], 
                 [pygame.Surface((world.dimensions[0]-world.border_width, world.border_width)), (world.border_width, world.dimensions[1]-world.border_width)], 
                 [pygame.Surface((world.border_width, world.dimensions[1]-world.border_width)), (0, world.border_width)]]
for surfaceinfo in surfacebounds: surfaceinfo[0].fill("White")

#RENDERING


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill("Black")
    for surfaceinfo in surfacebounds: screen.blit(surfaceinfo[0], surfaceinfo[1])

    for object in world.objects:
        if isinstance(object, objects.Circle):
            if object.colliding == False:

                pygame.draw.circle(screen, "White", object.position, object.radius)
            else:
                pygame.draw.circle(screen, "Red", object.position, object.radius)


    world.Run()

    pygame.display.update()

    clock.tick(60)

