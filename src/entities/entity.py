import pygame

class Entity:

    def __init__(self):
        
        self.position = pygame.Vector2((0, 0))
        self.alive = True