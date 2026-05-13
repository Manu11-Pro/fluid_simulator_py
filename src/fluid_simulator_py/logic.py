import pymunk
import pymunk.pygame_util
import pygame
import random

pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()

space = pymunk.Space()
space.gravity = (0, 900)

def make_cube(pos1, pos2):
    body = pymunk.Body(100, 100)
    body.position = (pos1, pos2)
    shape = pymunk.Poly.create_box(body, (10, 10))
    space.add(body, shape)

for i in range(10):
    make_cube(random.randint(10, 100), -100)

draw_options = pymunk.pygame_util.DrawOptions(screen)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    space.debug_draw(draw_options)
    pygame.display.flip()

    space.step(1/60.0)
    clock.tick(60)

pygame.quit()
