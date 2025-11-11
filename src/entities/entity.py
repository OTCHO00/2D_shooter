import pygame

class Entity:

    def __init__(self):
        
        self.position = pygame.Vector2((150, 150))
        self.angle = pygame.Vector2((0, 0))
        self.rotation = 0
        self.alive = True