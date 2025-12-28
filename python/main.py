import pygame
import math

from vectors import point2D, point3D

pygame.init()

WIDTH = 600
HEIGHT = 600

BACKGROUND = (16, 16, 16)
FOREGROUND = (80, 255, 80) 

screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()
dt = 0.1    


def point(p: point2D) -> None:
    x, y = p
    s = 20
    pygame.draw.rect(screen, FOREGROUND, pygame.Rect(x - s/2, y - s/2, s, s))

def line(p1: point2D, p2:point2D):
    pygame.draw.line(screen, FOREGROUND, 
                     p1.pos, p2.pos, 3)

def to_screen(p: point2D) -> point2D:
    return point2D(
        (p.x + 1) / 2 * WIDTH, 
        (1- (p.y + 1) / 2) * HEIGHT
    )


def project(p: point3D) -> point2D:
    x, y, z = p
    return point2D(x/z, y/z)

def translateZ(p:point3D, dz:float) -> point3D:
    x, y, z = p
    return point3D(x, y, z + dz)

def rotateXZ(p:point3D, angle: float) -> point3D:
    x, y, z = p
    c = math.cos(angle)
    s = math.sin(angle)

    return point3D(
        x*c-z*s,
        y,
        x*s+z*c
    )


vs: list[point3D] = [
    point3D(0.25, 0.25, 0.25),
    point3D(-0.25, 0.25, 0.25),
    point3D(-0.25, -0.25, 0.25),
    point3D(0.25, -0.25, 0.25),

    point3D(0.25, 0.25, -0.25),
    point3D(-0.25, 0.25, -0.25),
    point3D(-0.25, -0.25, -0.25),
    point3D(0.25, -0.25, -0.25),
]

fs = [
    [0, 1, 2, 3],
    [4, 5, 6, 7],
    [0, 4],
    [1, 5],
    [2, 6],
    [3, 7]
]

running = True

angle = 0

while running:

    screen.fill(BACKGROUND)

    angle += math.pi/4 * dt

    for f in fs:
        for i in range(len(f)):
            p1 = vs[f[i]]
            p2 = vs[f[(i + 1) % len(f)]]
            line(
                to_screen(project(translateZ(rotateXZ(p1, angle), 1))),
                to_screen(project(translateZ(rotateXZ(p2, angle), 1))),
            )

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    dt = clock.tick(60) / 1000
    dt = max(0.001, min(0.1, dt))

pygame.quit()
