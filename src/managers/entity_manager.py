
class EntityManager:

    def __init__(self):
        
        self.entities = []
        self.player = None

    def add(self, entity):
        
        self.entities.append(entity)

        if hasattr(entity, 'shoot_cooldown'):  
            self.player = entity

    def update_all(self, dt):

        if self.player:

            self.player.update(dt, self)

        for entity in self.entities:

            if entity != self.player:

                entity.update(dt)
        
        self.entities = [e for e in self.entities if e.alive]

    def render_all(self, fenetre):
        
        for entity in self.entities:

            entity.draw(fenetre)