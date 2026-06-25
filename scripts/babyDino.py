import pygame
import os

class BabyDino:
    def __init__(self, pos, image):
        self.pos = list(pos)
        self.image = image
        self.size = (image.get_width(), image.get_height())
        self.rect = pygame.Rect(self.pos[0], self.pos[1], *self.size)
    
    def update(self):
        self.rect.topleft = self.pos

    def render(self, surf, camera):
        surf.blit(self.image, (
            self.pos[0] - camera.offset.x,
            self.pos[1] - camera.offset.y
        ))





        