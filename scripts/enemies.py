import pygame

class sleepy_dino:
    def __init__(self, pos, images, animation_speed=0.04):
        self.images = images
        self.frame_index = 0
        self.animation_speed = animation_speed
        self.image = self.images[0]
        self.rect = self.images[1].get_rect(topright=pos)

        hitbox_x_offset = 30
        hitbox_y_offset = 30
        hitbox_width = 60
        hitbox_height = 30

        self.hitbox = pygame.Rect(
            pos[0] + hitbox_x_offset,
            pos[1] + hitbox_y_offset,
            hitbox_width,
            hitbox_height
        )
        

        #self.hitbox = pygame.Rect(self.rect.x + 20, self.rect.y + 30, self.rect.width - 40, self.rect.height - 40)

    def update(self):
        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.images):
            self.frame_index = 0
        
        self.hitbox.topleft = (
            self.rect.x + 30,
            self.rect.y + 40
        )
            
        #    self.hitbox.topleft = self.rect.topleft

    def render(self, surface):
        surface.blit(self.images[int(self.frame_index)], self.rect)

        pygame.draw.rect(surface, (255, 0, 0), self.hitbox, 2)

    def collides_with(self, player_rect):
        return self.hitbox.colliderect(player_rect)
