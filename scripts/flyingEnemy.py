import pygame

class FlyingEnemy:
    def __init__(self, pos, image):
        self.pos = list(pos)
        self.image = image
        self.rect = self.image.get_rect(topleft=self.pos)
        self.speed = 3
    
    def update(self):
        self.pos[0] -= self.speed  # move left
        self.rect.topleft = self.pos

    def render(self, screen, camera):
        screen.blit(self.image, (self.pos[0] - camera.offset.x, self.pos[1] - camera.offset.y))

    def collides_with(self, rect):
        return self.rect.colliderect(rect)