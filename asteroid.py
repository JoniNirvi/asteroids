import pygame, random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        split1_velocity = self.velocity.rotate(angle)
        split2_velocity = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        split1_asteroid = Asteroid(self.position.x, self.position.y,new_radius)
        split1_asteroid.velocity = split1_velocity * 1.2
        split2_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        split2_asteroid.velocity = split2_velocity * 1.2

