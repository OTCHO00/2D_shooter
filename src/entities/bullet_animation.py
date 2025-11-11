import pygame, math
from utils.config import VITESSE
from entities.entity import Entity

class GunShootAnimation(Entity):

    def __init__(self, position, direction):
        super().__init__()
        self.position = position.copy()
        self.direction = direction.normalize() if direction.length() > 0 else direction
        self.current_frame = 0
        self.time_since_last_frame = 0
        self.animation_speed = 0.05
        self.finished = False
        self.alive = True

        self.frames = [
            pygame.image.load("assets/sprites/Shot/Shot1.png"),
            pygame.image.load("assets/sprites/Shot/Shot2.png"),
            pygame.image.load("assets/sprites/Shot/Shot3.png")
        ]

    def update(self, dt):

        if self.finished:
            return
        
        self.position += self.direction * VITESSE * dt

        self.time_since_last_frame += dt

        if self.time_since_last_frame >= self.animation_speed:

            self.time_since_last_frame = 0
            self.current_frame += 1

            if self.current_frame >= len(self.frames):

                self.finished = True  
                self.alive = False

    def draw(self, fenetre):

        if not self.finished:

            image = self.frames[self.current_frame]
            angle = math.degrees(math.atan2(-self.direction.y, self.direction.x)) + 90
            rotated = pygame.transform.rotate(image, angle) 
            rect = rotated.get_rect(center=self.position)
            fenetre.blit(rotated, rect.topleft)