import pygame


class sleepy_dino:
    def __init__(self, pos, images, animation_speed=0.04):
        self.images = images
        self.frame_index = 0
        self.animation_speed = animation_speed
        self.image = self.images[0]
        self.rect = self.images[0].get_rect(topleft=pos)
        self.rect = self.images[1].get_rect(topright=pos)

        self.world_pos = list(pos)

        self.hitbox_x_offset = 20
        self.hitbox_y_offset = 30
        hitbox_width = self.rect.width - 40#250
        hitbox_height = self.rect.width - 60#200

        self.hitbox = pygame.Rect(
            self.rect.x + 20,#self.hitbox_x_offset,#pos[0] + hitbox_x_offset,
            self.rect.y + 30,#self.hitbox_y_offset,#pos[1] + hitbox_y_offset,
            hitbox_width,
            hitbox_height
        )
       
        #self.hitbox = pygame.Rect(self.rect.x, self.rect.y, self.rect.width, self.rect.height)

    def update(self):  # no surface needed — logic only
        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.images):
            self.frame_index = 0
    
        self.rect.topleft = self.world_pos
        self.hitbox.topleft = (
            self.rect.x + self.hitbox_x_offset,
            self.rect.y + self.hitbox_y_offset
        ) 
        #    self.hitbox.topleft = self.rect.topleft

    def render(self, surface, camera=None):
        if camera:
            screen_pos = (
                self.world_pos[0] - camera.offset.x,
                self.world_pos[1] - camera.offset.y
            )
            hitbox_screen = pygame.Rect(
                self.hitbox.x - camera.offset.x,
                self.hitbox.y - camera.offset.y,
                self.hitbox.width,
                self.hitbox.height
            )
        else:
            screen_pos = self.world_pos
            hitbox_screen = self.hitbox

        surface.blit(self.images[int(self.frame_index)], screen_pos)
        
       # pygame.draw.rect(surface, (255, 0, 0), hitbox_screen, 2) 


        if camera:
            hitbox_screen = pygame.Rect(
                self.hitbox.x - camera.offset.x,
                self.hitbox.y - camera.offset.y,
                self.hitbox.width,
                self.hitbox.height
            )
        else:
            hitbox_screen = self.hitbox

        #pygame.draw.rect(surface, (255, 0, 0), self.hitbox, 2)


    def collides_with(self, player_rect):
        return self.hitbox.colliderect(player_rect)