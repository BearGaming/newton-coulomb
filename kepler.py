import pygame
from pygame import Vector3
import random


WIDTH = 1000
HEIGHT = 1000
FPS = 120

# Define Colors 
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

## initialize pygame and create window
pygame.init()
pygame.mixer.init()  ## For sound
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("<Keplers Laws>")
clock = pygame.time.Clock()     ## For syncing the FPS

scale =(2 * 1.496e-8)# AU\

G = -6.67430e-11 * scale

m_Sun = 1.988416e30 * scale
m_Earth = 5.9722e24 * scale

class Particle:
    def __init__(self, position:Vector3, velocity, mass, color, radius):
        self.position = position + Vector3(WIDTH/2, HEIGHT/2, 0) 
        self.velocity = velocity
        self.m = mass
        self.E = 0

        self.color = color
        self.radius = radius

    def render(self, screen):
        self.previous = self.position
        pygame.draw.circle(screen, self.color, (self.position.x, self.position.y), self.radius, 0)

    def field(self, position):
        displacement = position - self.position
        strength = (G * self.m) / displacement.magnitude_squared()
        return strength * displacement.normalize()

    def apply_forces(self, force, dt):
        acceleration = force / self.m
        self.velocity += acceleration * dt
        self.position += self.velocity

class Star(Particle):
    def __init__(self, mass, position:Vector3 = Vector3(0,0,0), velocity = Vector3(0,0,0)):
        super().__init__(position,velocity, mass, YELLOW, 10)

class Planet(Particle):
    def __init__(self, mass, position:Vector3 = Vector3(WIDTH / 4,0,0), velocity:Vector3 = Vector3(0,0,0)):
        super().__init__(position, velocity, mass, BLUE, 5)   
'''
class System():
    def __init__(self, bodies = []):
        self.bodies = bodies

    def update(self, screen, dt):
        for a in self.bodies:
            gravity = Vector3(0,0,0)
            for b in self.bodies:
                if a == b: continue
                gravity += b.field(a.position)
            gravity *= a.m
            a.apply_forces(gravity, dt)
            a.render(screen)'''

class SolarSystem():
    def __init__(self, planets = [], star=Star(m_Sun)):
        self.star = star
        self.planets = planets

    def update(self, screen, dt):
        for a in self.planets:
            gravity = Vector3(0,0,0)
            for b in self.planets:
                if a == b: continue
                gravity += b.field(a.position)
            gravity += self.star.field(a.position)
            gravity *= a.m
            a.apply_forces(gravity, dt)
            a.render(screen)
        self.star.render(screen)


s = SolarSystem([Planet(m_Earth, velocity=Vector3(0,2,0)),Planet(m_Earth/8, position=Vector3(WIDTH / 4 - 20,0,0),velocity=Vector3(0,1.5,0))])

## Game loop
running = True

while running:
    clock.tick(FPS)
    dt = clock.tick(FPS)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    #3 Draw/render
    screen.fill(BLACK)
    s.update(screen, dt)
    pygame.display.flip()       

pygame.quit()