import random
import pygame
from logger import log_event
from circleshape import CircleShape
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        return self.position

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        first = self.velocity.rotate(angle)
        second = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        split_one: Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        split_two: Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        split_one.velocity = (first * 1.2)
        split_two.velocity = (second * 1.2)
        