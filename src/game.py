import pygame, sys
from world.wall import Wall
from entities.player import Player
from managers.entity_manager import EntityManager
from utils.config import HAUTEUR, LARGEUR, FPS

class Game:

    def __init__(self):

        pygame.init()        
        self.fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR))
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.manager = EntityManager()
        self.running = True

    def run(self):


        wall_haut = Wall(0, 0, LARGEUR, 20)
        wall_bas = Wall(0, HAUTEUR - 20, LARGEUR, 20)
        wall_droite = Wall(LARGEUR - 20, 0, 20, HAUTEUR)
        wall_gauche = Wall(0, 0, 20, HAUTEUR)
        wall_central = Wall(400, 300, 100, 100)
        
        self.manager.add(self.player)

        while self.running:

            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:

                    pygame.quit()
                    sys.exit()
            
            self.manager.update_all(dt)
            self.fenetre.fill((0, 0, 0))
            self.manager.render_all(self.fenetre)
            pygame.display.flip()
            self.clock.tick(FPS)
