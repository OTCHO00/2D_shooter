import pygame
from utils.config import GRAY

class Wall:

    def __init__(self, x, y, width, height):
        
        self.rect = pygame.rect.Rect(x, y, width, height)


    def draw(self, fenetre):
        
        pygame.draw.rect(fenetre, GRAY, self.rect)
