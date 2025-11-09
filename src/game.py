import pygame, sys
from utils.config import HAUTEUR, LARGEUR, FPS

class Game:

    def __init__(self):
        
        self.fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR))
        self.clock = pygame.time.Clock()
        self.running = True


    def run(self):

        pygame.init()

        while self.running:

            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:

                    pygame.quit()
                    sys.exit()

        self.fenetre.fill((0, 0, 0))
        pygame.display.flip()
        self.clock.tick(FPS)
