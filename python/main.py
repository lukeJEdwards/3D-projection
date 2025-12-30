import pygame
import math

from vectors import vec2, vec3

pygame.init()

WIDTH = 600
HEIGHT = 600

BACKGROUND = (16, 16, 16)
FOREGROUND = (80, 255, 80) 

screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()
dt = 0.1    


def draw_point(p: vec2) -> None:
    x, y = p
    s = 6
    pygame.draw.rect(screen, FOREGROUND, pygame.Rect(x - s/2, y - s/2, s, s))

def draw_line(p1: vec2, p2:vec2):
    pygame.draw.line(screen, FOREGROUND, 
                     p1.pos, p2.pos, 3)

def to_screen(p: vec2) -> vec2:
    return vec2(
        (p.x + 1) / 2 * WIDTH, 
        (1- (p.y + 1) / 2) * HEIGHT
    )

def project(p: vec3) -> vec2:
    x, y, z = p
    return vec2(x/z, y/z)


def read_obj(filename:str) -> tuple[list[vec3], list[list[int]]]:
    vs = []
    fs = []

    with open(filename, "r") as file:
        while line := file.readline():
            if line[:2] == "v ":
                vs.append(vec3(*map(float, line[2:].strip().split(" "))))
            elif line[:2] == "f ":
                face = []
                polygon_info = line[2:].strip().split(" ")
                for vertex_info in polygon_info:
                    v, vt, vn = map(int, vertex_info.split("/"))
                    face.append(v-1)
                fs.append(face)

    return (vs, fs)
                


vs: list[vec3] = [
    vec3(0.25, 0.25, 0.25),
    vec3(-0.25, 0.25, 0.25),
    vec3(-0.25, -0.25, 0.25),
    vec3(0.25, -0.25, 0.25),

    vec3(0.25, 0.25, -0.25),
    vec3(-0.25, 0.25, -0.25),
    vec3(-0.25, -0.25, -0.25),
    vec3(0.25, -0.25, -0.25),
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

vs, fs = read_obj("./monkey.obj")


while running:

    screen.fill(BACKGROUND)

    angle += math.pi/4 * dt

    # for v in vs:
    #     draw_point(to_screen(project(v.rotateXZ(angle).translate([0,0,3]))))

    for f in fs:
        for i in range(len(f)):
            p1 = vs[f[i]]
            p2 = vs[f[(i + 1) % len(f)]]
            draw_line(
                to_screen(project(p1.rotateXZ(angle).translate([0,0,3]))),
                to_screen(project(p2.rotateXZ(angle).translate([0,0,3])))
            )

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    dt = clock.tick(60) / 1000
    dt = max(0.001, min(0.1, dt))

pygame.quit()
