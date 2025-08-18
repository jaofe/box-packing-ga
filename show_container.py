import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


def draw_box(x, y, z, l, h, w, color):
    glColor3f(*color)
    glBegin(GL_LINES)

    glVertex3f(x, y, z);          glVertex3f(x + l, y, z)
    glVertex3f(x + l, y, z);      glVertex3f(x + l, y, z + w)
    glVertex3f(x + l, y, z + w);  glVertex3f(x, y, z + w)
    glVertex3f(x, y, z + w);      glVertex3f(x, y, z)

    glVertex3f(x, y + h, z);          glVertex3f(x + l, y + h, z)
    glVertex3f(x + l, y + h, z);      glVertex3f(x + l, y + h, z + w)
    glVertex3f(x + l, y + h, z + w);  glVertex3f(x, y + h, z + w)
    glVertex3f(x, y + h, z + w);      glVertex3f(x, y + h, z)

    glVertex3f(x, y, z);          glVertex3f(x, y + h, z)
    glVertex3f(x + l, y, z);      glVertex3f(x + l, y + h, z)
    glVertex3f(x + l, y, z + w);  glVertex3f(x + l, y + h, z + w)
    glVertex3f(x, y, z + w);      glVertex3f(x, y + h, z + w)

    glEnd()


def show(container):
    pygame.init()
    display = (1000, 800)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    gluPerspective(45, display[0] / display[1], 0.1, 5000)
    glTranslatef(-container.length / 2, -container.height / 2, -1000)

    glEnable(GL_DEPTH_TEST)

    clock = pygame.time.Clock()
    running = True
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glColor3f(1, 1, 1)
        glBegin(GL_LINES)
        l, h, w = container.length, container.height, container.width
        edges = [
            ((0, 0, 0), (l, 0, 0)),
            ((l, 0, 0), (l, 0, w)),
            ((l, 0, w), (0, 0, w)),
            ((0, 0, w), (0, 0, 0)),

            ((0, h, 0), (l, h, 0)),
            ((l, h, 0), (l, h, w)),
            ((l, h, w), (0, h, w)),
            ((0, h, w), (0, h, 0)),

            ((0, 0, 0), (0, h, 0)),
            ((l, 0, 0), (l, h, 0)),
            ((l, 0, w), (l, h, w)),
            ((0, 0, w), (0, h, w)),
        ]
        for e in edges:
            glVertex3f(*e[0])
            glVertex3f(*e[1])
        glEnd()

        for box in container.placed_boxes:
            draw_box(
                box.pos[0],    
                box.pos[2],       
                box.pos[1],      
                box.length,
                box.height,
                box.width,
                (0.5, 0.2, 0.8)
            )

        pygame.display.flip()

    pygame.quit()
