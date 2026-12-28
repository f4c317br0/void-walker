import math
import random
import arcade
from arcade.particles import particle


class Particle:
    def __init__(self, x, y, color, speed, angle):
        self.x = x
        self.y = y
        self.velocity_x = math.cos(angle) * speed
        self.velocity_y = math.sin(angle) * speed
        self.color = color
        self.radius = random.uniform(3, 7)
        self.lifetime = random.uniform(0.25, 0.55)
        self.max_lifetime = self.lifetime

    def update(self, delta_time):
        self.x += self.velocity_x * delta_time
        self.y += self.velocity_y * delta_time

        self.velocity_x *= 0.97
        self.velocity_y *= 0.97

        self.velocity_y -= delta_time * 100
        self.lifetime -= delta_time

    def draw(self):
        if self.lifetime <= 0:
            return

        alpha = int(255 * self.lifetime / self.max_lifetime)
        color = (self.color[0], self.color[1], self.color[2], alpha)
        arcade.draw_circle_filled(self.x, self.y, self.radius, color)

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color, count=12, speed=160):
        for _ in range(count):
            angle = random.uniform(0, math.tau)
            particle = Particle(x, y, color, random.uniform(speed*0.5, speed), angle)
            self.particles.append(particle)

    def update(self, delta_time):
        for particle in self.particles:
            particle.update(delta_time)
        self.particles = [particle for particle in self.particles if particle.lifetime > 0]

    def draw(self):
        for particle in self.particles:
            particle.draw()
