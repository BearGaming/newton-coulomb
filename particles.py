import pygame
from pygame import Vector2
import random


WIDTH = 1000
HEIGHT = 1000
FPS = 100

# Define Colors 
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

## initialize pygame and create window
pygame.init()
pygame.font.init()
pygame.mixer.init()  ## For sound
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("<Keplers Laws>")
my_font = pygame.font.SysFont('Times New Roman', 30)
clock = pygame.time.Clock()     ## For syncing the FPS

scale =(5e9)

k = 8.99e-9 * scale
bond_scale = 1 * scale

e = 1.60e-19 * scale
m_proton = 1.67e-27 * scale
m_electron = 9.11e-31 * scale

class Particle:
    def __init__(self, position:Vector2, velocity, charge, mass, color, radius, name):
        self.position = position + Vector2(WIDTH/2, HEIGHT/2) 
        self.velocity = velocity
        self.q = charge
        self.m = mass

        self.color = color
        self.radius = radius

        self.toggled = True
        self.name = name

    def render(self, screen):
        self.previous = self.position
        pygame.draw.circle(screen, self.color, (self.position.x, self.position.y), self.radius, 0)

    def field(self, position):
        displacement = position - self.position
        strength = (k * self.q) / displacement.magnitude_squared()
        return strength * displacement.normalize()

    def apply_forces(self, force, dt):
        if not self.toggled: return
        acceleration = force / self.m
        self.velocity += acceleration * dt
        self.position += self.velocity

class Proton(Particle):
    def __init__(self, charge=e, mass=m_proton, position:Vector2 = Vector2(0,0), velocity = Vector2(0,0), name="p+"):
        super().__init__(position,velocity, charge, mass, RED, 10, name)

class Electron(Particle):
    def __init__(self, charge=-1*e, mass=m_electron, position:Vector2 = Vector2(WIDTH / 4,0), velocity:Vector2 = Vector2(0,0), name="e-"):
        super().__init__(position, velocity, charge, mass, BLUE, 5, name)   

class Atom(Particle):
    def __init__(self, charge=0, mass=m_proton, position:Vector2 = Vector2(WIDTH / 4,0), velocity:Vector2 = Vector2(0,0), name="Atom"):
        super().__init__(position, velocity, charge, mass, BLUE, 5, name) 

        def field(self, position):
            displacement = position - self.position
            strength = (k * self.q) / displacement.magnitude()
            return strength * displacement.normalize()


class System():
    def __init__(self, bodies = []):
        self.bodies = bodies

    def update(self, screen, dt):
        
        count = 1
        for a in self.bodies:
            coulomb = Vector2(0,0)
            for b in self.bodies:
                if a == b: continue
                coulomb += b.field(a.position)
            coulomb *= a.q
            a.apply_forces(coulomb, dt)
            a.render(screen)

            start = (a.position.x, a.position.y)
            end = (20*a.velocity + a.position)
            end = (end.x, end.y)
            pygame.draw.line(screen, RED, start, end, 1)

            text_surface = my_font.render(f'{a.name}: {a.velocity.magnitude()} m/s', False, GREEN)
            screen.blit(text_surface, (100,HEIGHT - count * 50))
            count += 1


bodies = [
    Electron(
        position=Vector2(0,300),
        velocity=Vector2(-1,0)
        ),

    Electron(
        position=Vector2(300,300),
        velocity=Vector2(0.2,0)
        )
    ]


system = System(bodies)


## Game loop
running = True

while running:
    clock.tick(FPS/2)
    dt = clock.tick(FPS)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        

    #3 Draw/render
    screen.fill(BLACK)
    system.update(screen, dt)
    pygame.display.flip()       

    for body in bodies:
        x = body.position.x
        y = body.position.y
        p=20
        if (x-p < pygame.mouse.get_pos()[0] < x+p) and (y-p < pygame.mouse.get_pos()[1] < y+p):
            if event.type == pygame.MOUSEBUTTONDOWN:
                body.toggled = False                    
            elif event.type == pygame.MOUSEBUTTONUP:
                body.toggled = True
        if not body.toggled:
                body.position.x = pygame.mouse.get_pos()[0]
                body.position.y = pygame.mouse.get_pos()[1]
    
pygame.quit()