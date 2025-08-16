import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

def draw_box(x, y, z, l, w, h, color):
    glColor3f(*color)
    glBegin(GL_LINES)
    
    glVertex3f(x, y, z); glVertex3f(x + l, y, z)
    glVertex3f(x + l, y, z); glVertex3f(x + l, y + w, z)
    glVertex3f(x + l, y + w, z); glVertex3f(x, y + w, z)
    glVertex3f(x, y + w, z); glVertex3f(x, y, z)

    glVertex3f(x, y, z + h); glVertex3f(x + l, y, z + h)
    glVertex3f(x + l, y, z + h); glVertex3f(x + l, y + w, z + h)
    glVertex3f(x + l, y + w, z + h); glVertex3f(x, y + w, z + h)
    glVertex3f(x, y + w, z + h); glVertex3f(x, y, z + h)

    glVertex3f(x, y, z); glVertex3f(x, y, z + h)
    glVertex3f(x + l, y, z); glVertex3f(x + l, y, z + h)
    glVertex3f(x + l, y + w, z); glVertex3f(x + l, y + w, z + h)
    glVertex3f(x, y + w, z); glVertex3f(x, y + w, z + h)

    glEnd()

def show(container):
    pygame.init()
    display = (1000, 800)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    gluPerspective(45, display[0] / display[1], 0.1, 2000)
    glTranslatef(-container.length/2, -container.width/2, -1600)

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
        l, w, h = container.length, container.width, container.height
        edges = [
            ((0,0,0),(l,0,0)), ((l,0,0),(l,w,0)), ((l,w,0),(0,w,0)), ((0,w,0),(0,0,0)),
            ((0,0,h),(l,0,h)), ((l,0,h),(l,w,h)), ((l,w,h),(0,w,h)), ((0,w,h),(0,0,h)),
            ((0,0,0),(0,0,h)), ((l,0,0),(l,0,h)), ((l,w,0),(l,w,h)), ((0,w,0),(0,w,h))
        ]
        for e in edges:
            glVertex3f(*e[0])
            glVertex3f(*e[1])
        glEnd()

        for box in container.placed_boxes:
            draw_box(*box.pos, box.length, box.width, box.height, (0.5, 0.2, 0.8))

        pygame.display.flip()

    pygame.quit()
