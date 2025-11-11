import pygame
from utils.config import VITESSE

class CollisionManager:

    @staticmethod
    def check_collision(player, walls ):

        for wall in walls:

            if wall.rect.colliderect(player.rect):
                
                overlaps = {
                    "overlap_right" : player.rect.right - wall.rect.left, 
                    "overlap_left" : wall.rect.right - player.rect.left,
                    "overlap_bottom" : player.rect.bottom - wall.rect.top,
                    "overlap_top" : abs(wall.rect.top - player.rect.bottom)
                }

                overlap_min = min(overlaps, key=overlaps.get)

                if overlap_min == "overlap_right":

                    player.rect.right = wall.rect.left

                elif overlap_min == "overlap_left":

                    player.rect.left = wall.rect.right

                elif overlap_min == "overlap_bottom":

                    player.rect.bottom = wall.rect.top

                elif overlap_min == "overlap_top":

                    player.rect.top = wall.rect.bottom

                
                player.position = pygame.Vector2(player.rect.center)
                break