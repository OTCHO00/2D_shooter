import pygame
from entities.entity import Entity
from utils.config import VITESSE_BULLET, LARGEUR, HAUTEUR

class Bullet(Entity):

    def __init__(self, position, direction):
        
        super().__init__()
        self.position = position.copy()
        self.direction = direction.normalize() if direction.length() > 0 else direction
        self.vitesse = VITESSE_BULLET
        self.image = pygame.image.load("assets/sprites/Shot/Shot4.png")
        self.alive = True
        
    def update(self, dt):

        self.position += self.direction * self.vitesse * dt

        if (self.position.x < -50 or self.position.x > LARGEUR + 50 or self.position.y < -50 or self.position.y > HAUTEUR + 50):
            
            self.alive = False

    def draw(self, fenetre):

        angle = -self.direction.angle_to(pygame.Vector2(1, 0)) - 90
        rotated = pygame.transform.rotate(self.image, angle)
        rect = rotated.get_rect(center=self.position)
        fenetre.blit(rotated, rect.topleft)

