import pygame, math
from pygame.locals import *
from utils.config import VITESSE
from entities.entity import Entity
from entities.bullet import Bullet
from entities.bullet_animation import GunShootAnimation

class Player(Entity):

    def __init__(self):
        super().__init__()

        self.current_animation = "idle"
        self.current_frame = 0
        self.animation_speed = 0.1
        self.time_since_last_frame = 0
        self.shoot_cooldown = 0.2
        self.time_since_last_shot = 0
 
        self.animations = {
            "idle" : [pygame.image.load("assets/sprites/rifle/rifle8.png")],
            "walk" : [pygame.image.load("assets/sprites/rifle/rifle1.png"),
                      pygame.image.load("assets/sprites/rifle/rifle2.png"),
                      pygame.image.load("assets/sprites/rifle/rifle3.png"),
                      pygame.image.load("assets/sprites/rifle/rifle4.png"),
                      pygame.image.load("assets/sprites/rifle/rifle5.png"),
                      pygame.image.load("assets/sprites/rifle/rifle6.png"),
                      pygame.image.load("assets/sprites/rifle/rifle7.png")],
            "shoot" : [pygame.image.load("assets/sprites/rifle/rifle9.png")],
            "death" : [pygame.image.load("assets/sprites/death/death000.png"),
                       pygame.image.load("assets/sprites/death/death001.png"),
                       pygame.image.load("assets/sprites/death/death002.png"),
                       pygame.image.load("assets/sprites/death/death003.png")]
        }

        self.rect = self.animations["idle"][0].get_rect()
        self.rect.x = self.position.x
        self.rect.y = self.position.y


    
    def update(self, dt, entity_manager):

        direction = pygame.Vector2(0, 0)
        key = pygame.key.get_pressed()
            
        if key[K_z]:

            direction.y -= 1

        if key[K_s]:

            direction.y += 1

        if key[K_q]:

            direction.x -= 1

        if key[K_d]:

            direction.x += 1

        if direction.length() > 0:

            direction = direction.normalize()
        
        self.position += direction * VITESSE * dt
        self.rect.center = self.position

        self.time_since_last_shot += dt
        buttons = pygame.mouse.get_pressed()

        if buttons[0] and self.time_since_last_shot >= self.shoot_cooldown:

            mx, my = pygame.mouse.get_pos()
            shoot_dir = pygame.Vector2(mx - self.position.x, my - self.position.y)

            if shoot_dir.length() > 0:

                shoot_dir = shoot_dir.normalize()
            
            perp = pygame.Vector2(-shoot_dir.y, shoot_dir.x)
            canon_pos = self.position + shoot_dir * 20 + perp * +2
            shoot_anim = GunShootAnimation(canon_pos, shoot_dir)
            entity_manager.add(shoot_anim)

            bullet = Bullet(canon_pos, shoot_dir)
            entity_manager.add(bullet)

            self.time_since_last_shot = 0


            self.shoot_anim_timer = 0.1

        self.shoot_anim_timer = max(getattr(self, 'shoot_anim_timer', 0) - dt, 0)

        if self.shoot_anim_timer > 0:

            new_animation = "shoot"

        elif direction.length() > 0:

            new_animation = "walk"

        elif key[K_SPACE]:

            new_animation = "death"

        else:

            new_animation = "idle"
    
        if new_animation != self.current_animation:
            
            self.current_animation = new_animation
            self.current_frame = 0
            self.time_since_last_frame = 0
        
        self.time_since_last_frame += dt

        if self.time_since_last_frame >= self.animation_speed:

            self.time_since_last_frame = 0
            self.current_frame += 1

            if self.current_frame >= len(self.animations[self.current_animation]):

                self.current_frame = 0

        mx, my = pygame.mouse.get_pos()
        dx, dy = mx - self.position.x, my - self.position.y
        self.rotation = math.degrees(math.atan2(-dy, dx)) + 90
        

    def draw(self, fenetre):

        image = self.animations[self.current_animation][self.current_frame]
        image = pygame.transform.rotate(image, self.rotation)
        rect = image.get_rect(center=self.position)
        fenetre.blit(image, rect.topleft)
