import pygame, sys
from world.wall import Wall
from entities.player import Player
from utils.config import HAUTEUR, LARGEUR, FPS
from managers.collision_manager import CollisionManager
from managers.entity_manager import EntityManager


class Game:

    def __init__(self):

        pygame.init()        
        self.fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR))
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.manager = EntityManager()
        self.running = True

        self.walls = [
                        Wall(0, 0, LARGEUR, 20), 
                        Wall(0, HAUTEUR - 20, LARGEUR, 20), 
                        Wall(LARGEUR - 20, 0, 20, HAUTEUR),
                        Wall(0, 0, 20, HAUTEUR),
                        Wall(400, 300, 100, 100)
        ]               

    def run(self):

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
            
            for wall in self.walls:

                wall.draw(self.fenetre)

            CollisionManager.check_collision(self.player, self.walls)

            pygame.display.flip()
