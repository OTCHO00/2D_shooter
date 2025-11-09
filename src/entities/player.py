import pygame
from entity import Entity
from utils.config import HAUTEUR, LARGEUR

class Player(Entity):
    
    def move(self, direction):

        if direction == "UP" and 0 <= self.position.y - 1 < HAUTEUR:
            self.position.y -= 1

        if direction == "DOWN" and 0 <= self.position.y + 1 < HAUTEUR:
            self.position.y += 1

        if direction == "LEFT" and 0 <= self.position.x - 1 < LARGEUR:
            self.position.x -= 1

        if direction == "RIGHT" and 0 <= self.position.x + 1 < LARGEUR:
            self.position.x += 1

    def draw(self, fenetre):

        pygame.draw.circle(fenetre, )