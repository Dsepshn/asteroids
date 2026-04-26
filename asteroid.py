from circleshape import CircleShape
from constants import *
from logger import log_event, log_state
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self,screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        old_radius = self.radius
        self.kill()
        if old_radius<= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        Ast_va1 = self.velocity.rotate(angle)
        Ast_va2 = self.velocity.rotate(angle * -1)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        Ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
        Ast_2 = Asteroid(self.position.x, self.position.y, new_radius)
        Ast_1.velocity = Ast_va1 * 1.2
        Ast_2.velocity = Ast_va2 * 1.2


        
